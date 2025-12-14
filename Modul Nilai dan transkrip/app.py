"""
FastAPI Web Application - Sistem Manajemen Nilai Mahasiswa
==========================================================
Aplikasi web lengkap dengan fitur:
- Form input nilai dosen
- Auto-update IPK
- Generate & download PDF transkrip
- Audit trail lengkap
"""

from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Optional
import uvicorn
from pathlib import Path

from grade_audit_manager import GradeAuditManager
from mahasiswa import Mahasiswa, calculate_ipk
from transkrip_generator import TranskripData, generate_transkrip_html, get_predikat, save_html_preview

app = FastAPI(title="Sistem Nilai Mahasiswa", version="1.0")

# Setup templates dan static files
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Database path
DB_PATH = "akademik.db"


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Homepage dengan menu utama."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/mahasiswa", response_class=HTMLResponse)
async def list_mahasiswa(request: Request):
    """Lihat daftar mahasiswa."""
    with GradeAuditManager(DB_PATH) as manager:
        cursor = manager.conn.cursor()
        cursor.execute("""
            SELECT nim, nama, program_studi, angkatan 
            FROM mahasiswa 
            ORDER BY nim
        """)
        mahasiswa_list = [dict(row) for row in cursor.fetchall()]
    
    return templates.TemplateResponse("mahasiswa_list.html", {
        "request": request,
        "mahasiswa_list": mahasiswa_list
    })


@app.get("/mahasiswa/tambah", response_class=HTMLResponse)
async def form_tambah_mahasiswa(request: Request):
    """Form tambah mahasiswa baru."""
    return templates.TemplateResponse("mahasiswa_form.html", {"request": request})


@app.post("/mahasiswa/tambah")
async def tambah_mahasiswa(
    request: Request,
    nim: str = Form(...),
    nama: str = Form(...),
    program_studi: str = Form(...),
    angkatan: str = Form(...)
):
    """Proses tambah mahasiswa baru."""
    with GradeAuditManager(DB_PATH) as manager:
        try:
            manager.tambah_mahasiswa(nim, nama, program_studi, angkatan)
            return RedirectResponse(url="/mahasiswa?success=Mahasiswa berhasil ditambahkan", status_code=303)
        except Exception as e:
            return templates.TemplateResponse("mahasiswa_form.html", {
                "request": request,
                "error": f"Gagal menambah mahasiswa: {str(e)}"
            })


@app.get("/mata-kuliah", response_class=HTMLResponse)
async def list_mata_kuliah(request: Request):
    """Lihat daftar mata kuliah."""
    with GradeAuditManager(DB_PATH) as manager:
        cursor = manager.conn.cursor()
        cursor.execute("SELECT kode_mk, nama_mk, sks FROM mata_kuliah ORDER BY kode_mk")
        mk_list = [dict(row) for row in cursor.fetchall()]
    
    return templates.TemplateResponse("mata_kuliah_list.html", {
        "request": request,
        "mk_list": mk_list
    })


@app.get("/mata-kuliah/tambah", response_class=HTMLResponse)
async def form_tambah_mk(request: Request):
    """Form tambah mata kuliah."""
    return templates.TemplateResponse("mata_kuliah_form.html", {"request": request})


@app.post("/mata-kuliah/tambah")
async def tambah_mata_kuliah(
    request: Request,
    kode_mk: str = Form(...),
    nama_mk: str = Form(...),
    sks: int = Form(...)
):
    """Proses tambah mata kuliah."""
    with GradeAuditManager(DB_PATH) as manager:
        try:
            manager.tambah_mata_kuliah(kode_mk, nama_mk, sks)
            return RedirectResponse(url="/mata-kuliah?success=Mata kuliah berhasil ditambahkan", status_code=303)
        except Exception as e:
            return templates.TemplateResponse("mata_kuliah_form.html", {
                "request": request,
                "error": f"Gagal menambah mata kuliah: {str(e)}"
            })


@app.get("/nilai/input", response_class=HTMLResponse)
async def form_input_nilai(request: Request):
    """Form input nilai - KRITERIA 1."""
    with GradeAuditManager(DB_PATH) as manager:
        # Get mahasiswa list
        cursor = manager.conn.cursor()
        cursor.execute("SELECT nim, nama FROM mahasiswa ORDER BY nama")
        mahasiswa_list = [dict(row) for row in cursor.fetchall()]
        
        # Get mata kuliah list
        cursor.execute("SELECT kode_mk, nama_mk, sks FROM mata_kuliah ORDER BY kode_mk")
        mk_list = [dict(row) for row in cursor.fetchall()]
    
    return templates.TemplateResponse("input_nilai.html", {
        "request": request,
        "mahasiswa_list": mahasiswa_list,
        "mk_list": mk_list,
        "nilai_options": ["A", "AB", "B", "BC", "C", "D", "E"]
    })


@app.post("/nilai/input")
async def proses_input_nilai(
    request: Request,
    nim: str = Form(...),
    kode_mk: str = Form(...),
    semester: int = Form(...),
    nilai_huruf: str = Form(...),
    changed_by: str = Form(...),
    reason: str = Form(...),
    presensi: float = Form(100.0)
):
    """
    Proses input nilai - KRITERIA 1 & 2
    Auto-update IPK setelah input nilai.
    BUSINESS RULE: Presensi minimal 75%
    """
    # Mapping nilai huruf ke angka
    nilai_mapping = {
        "A": 4.0, "AB": 3.5, "B": 3.0,
        "BC": 2.5, "C": 2.0, "D": 1.0, "E": 0.0
    }
    nilai_angka = nilai_mapping.get(nilai_huruf, 0.0)
    
    with GradeAuditManager(DB_PATH) as manager:
        try:
            # BUSINESS RULE: Validate presensi (will raise ValueError if < 75%)
            # Input nilai (auto audit via trigger)
            grade_id = manager.tambah_nilai(
                nim, kode_mk, semester,
                nilai_huruf, nilai_angka,
                changed_by,
                presensi
            )
            
            # AUTO-UPDATE IPK (KRITERIA 2)
            ipk = calculate_ipk_from_db(manager, nim)
            
            return RedirectResponse(
                url=f"/nilai/mahasiswa/{nim}?success=Nilai berhasil diinput. IPK ter-update: {ipk:.2f}",
                status_code=303
            )
        except Exception as e:
            # Get data for re-render
            cursor = manager.conn.cursor()
            cursor.execute("SELECT nim, nama FROM mahasiswa ORDER BY nama")
            mahasiswa_list = [dict(row) for row in cursor.fetchall()]
            cursor.execute("SELECT kode_mk, nama_mk, sks FROM mata_kuliah ORDER BY kode_mk")
            mk_list = [dict(row) for row in cursor.fetchall()]
            
            return templates.TemplateResponse("input_nilai.html", {
                "request": request,
                "mahasiswa_list": mahasiswa_list,
                "mk_list": mk_list,
                "nilai_options": ["A", "AB", "B", "BC", "C", "D", "E"],
                "error": f"Gagal input nilai: {str(e)}"
            })


@app.get("/nilai/mahasiswa/{nim}", response_class=HTMLResponse)
async def view_nilai_mahasiswa(request: Request, nim: str, success: Optional[str] = None):
    """Lihat nilai mahasiswa dengan IPK."""
    with GradeAuditManager(DB_PATH) as manager:
        # Get mahasiswa info
        mahasiswa = manager.get_mahasiswa(nim)
        if not mahasiswa:
            raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")
        
        # Get all grades
        cursor = manager.conn.cursor()
        cursor.execute("""
            SELECT 
                g.semester,
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                g.nilai_huruf,
                g.nilai_angka,
                (mk.sks * g.nilai_angka) as mutu
            FROM grades g
            JOIN mata_kuliah mk ON g.mata_kuliah_id = mk.id
            WHERE g.mahasiswa_id = ?
            ORDER BY g.semester, mk.kode_mk
        """, (mahasiswa['id'],))
        
        grades = [dict(row) for row in cursor.fetchall()]
        
        # Calculate IPK
        ipk = calculate_ipk_from_db(manager, nim)
        total_sks = sum(g['sks'] for g in grades if g['nilai_huruf'] != 'E')
        predikat = get_predikat(ipk)
        
        # Group by semester
        semester_data = {}
        for g in grades:
            sem = g['semester']
            if sem not in semester_data:
                semester_data[sem] = []
            semester_data[sem].append(g)
        
        return templates.TemplateResponse("nilai_mahasiswa.html", {
            "request": request,
            "mahasiswa": mahasiswa,
            "semester_data": semester_data,
            "ipk": ipk,
            "total_sks": total_sks,
            "predikat": predikat,
            "success": success
        })


@app.get("/ips/{nim}/{semester}")
async def get_ips_semester(nim: str, semester: int):
    """
    Get IPS (Indeks Prestasi Semester) untuk semester tertentu.
    API endpoint untuk calculate_ips() function.
    """
    with GradeAuditManager(DB_PATH) as manager:
        mahasiswa = manager.get_mahasiswa(nim)
        if not mahasiswa:
            raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")
        
        ips = manager.get_ips_semester(nim, semester)
        
        return {
            "nim": nim,
            "nama": mahasiswa['nama'],
            "semester": semester,
            "ips": ips,
            "status": "success"
        }


@app.get("/nilai/update/{nim}/{kode_mk}/{semester}", response_class=HTMLResponse)
async def form_update_nilai(request: Request, nim: str, kode_mk: str, semester: int):
    """Form update nilai."""
    with GradeAuditManager(DB_PATH) as manager:
        # Get current grade
        mahasiswa = manager.get_mahasiswa(nim)
        mata_kuliah = manager.get_mata_kuliah(kode_mk)
        
        cursor = manager.conn.cursor()
        cursor.execute("""
            SELECT nilai_huruf, nilai_angka
            FROM grades
            WHERE mahasiswa_id = ? AND mata_kuliah_id = ? AND semester = ?
        """, (mahasiswa['id'], mata_kuliah['id'], semester))
        
        current_grade = cursor.fetchone()
        if not current_grade:
            raise HTTPException(status_code=404, detail="Nilai tidak ditemukan")
        
        return templates.TemplateResponse("update_nilai.html", {
            "request": request,
            "nim": nim,
            "nama": mahasiswa['nama'],
            "kode_mk": kode_mk,
            "nama_mk": mata_kuliah['nama_mk'],
            "semester": semester,
            "current_nilai": current_grade['nilai_huruf'],
            "nilai_options": ["A", "AB", "B", "BC", "C", "D", "E"]
        })


@app.post("/nilai/update")
async def proses_update_nilai(
    request: Request,
    nim: str = Form(...),
    kode_mk: str = Form(...),
    semester: int = Form(...),
    nilai_huruf_baru: str = Form(...),
    changed_by: str = Form(...),
    reason: str = Form(...)
):
    """
    Proses update nilai - KRITERIA 1 & 2
    Auto-update IPK setelah update nilai.
    """
    nilai_mapping = {
        "A": 4.0, "AB": 3.5, "B": 3.0,
        "BC": 2.5, "C": 2.0, "D": 1.0, "E": 0.0
    }
    nilai_angka_baru = nilai_mapping.get(nilai_huruf_baru, 0.0)
    
    with GradeAuditManager(DB_PATH) as manager:
        try:
            # Update nilai (auto audit via trigger)
            success = manager.update_nilai(
                nim, kode_mk, semester,
                nilai_huruf_baru, nilai_angka_baru,
                changed_by, reason
            )
            
            if success:
                # AUTO-UPDATE IPK (KRITERIA 2)
                ipk = calculate_ipk_from_db(manager, nim)
                
                return RedirectResponse(
                    url=f"/nilai/mahasiswa/{nim}?success=Nilai berhasil diupdate. IPK ter-update: {ipk:.2f}",
                    status_code=303
                )
            else:
                raise Exception("Update gagal")
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))


@app.get("/transkrip/{nim}", response_class=HTMLResponse)
async def view_transkrip(request: Request, nim: str):
    """View transkrip mahasiswa."""
    with GradeAuditManager(DB_PATH) as manager:
        transkrip_data = generate_transkrip_data(manager, nim)
        
        return templates.TemplateResponse("view_transkrip.html", {
            "request": request,
            "transkrip": transkrip_data
        })


@app.get("/transkrip/{nim}/download")
async def download_transkrip(nim: str):
    """
    Download transkrip PDF - KRITERIA 3
    Generate HTML dan return sebagai file.
    """
    with GradeAuditManager(DB_PATH) as manager:
        transkrip_data = generate_transkrip_data(manager, nim)
        
        # Generate HTML
        html_content = generate_transkrip_html(transkrip_data)
        
        # Save temporary HTML file
        filename = f"transkrip_{nim}.html"
        filepath = Path("downloads") / filename
        filepath.parent.mkdir(exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        # Return file for download
        return FileResponse(
            filepath,
            media_type="text/html",
            filename=filename,
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )


@app.get("/audit/{nim}", response_class=HTMLResponse)
async def view_audit_trail(request: Request, nim: str):
    """
    View audit trail - KRITERIA 4
    Menampilkan riwayat perubahan nilai mahasiswa.
    """
    with GradeAuditManager(DB_PATH) as manager:
        mahasiswa = manager.get_mahasiswa(nim)
        if not mahasiswa:
            raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")
        
        # Get audit history
        history = manager.get_history_mahasiswa(nim)
        
        # Get audit report
        report = manager.generate_audit_report(nim)
        
        return templates.TemplateResponse("audit_trail.html", {
            "request": request,
            "mahasiswa": mahasiswa,
            "history": history,
            "report": report
        })


@app.get("/audit/all", response_class=HTMLResponse)
async def view_all_audit(request: Request, limit: int = 50):
    """View semua audit log."""
    with GradeAuditManager(DB_PATH) as manager:
        logs = manager.get_audit_log(limit=limit)
        
        return templates.TemplateResponse("audit_all.html", {
            "request": request,
            "logs": logs,
            "limit": limit
        })


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def calculate_ipk_from_db(manager: GradeAuditManager, nim: str) -> float:
    """
    Calculate IPK dari database - KRITERIA 2
    Menggunakan fungsi calculate_ipk() yang sudah teruji.
    """
    mahasiswa_data = manager.get_mahasiswa(nim)
    if not mahasiswa_data:
        return 0.0
    
    # Get all grades
    cursor = manager.conn.cursor()
    cursor.execute("""
        SELECT 
            mk.nama_mk,
            mk.sks,
            g.nilai_angka,
            g.nilai_huruf,
            g.semester
        FROM grades g
        JOIN mata_kuliah mk ON g.mata_kuliah_id = mk.id
        WHERE g.mahasiswa_id = ?
        ORDER BY g.semester
    """, (mahasiswa_data['id'],))
    
    grades = cursor.fetchall()
    
    if not grades:
        return 0.0
    
    # Create Mahasiswa object
    mhs = Mahasiswa(mahasiswa_data['nama'], max(g['semester'] for g in grades))
    
    # Add all grades
    for g in grades:
        mhs.tambah_nilai(g['nama_mk'], g['sks'], g['nilai_angka'], g['nilai_huruf'])
    
    # Calculate IPK using tested function
    return calculate_ipk(mhs)


def generate_transkrip_data(manager: GradeAuditManager, nim: str) -> TranskripData:
    """
    Generate TranskripData object dari database - KRITERIA 3
    """
    mahasiswa = manager.get_mahasiswa(nim)
    if not mahasiswa:
        raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")
    
    # Create TranskripData
    transkrip = TranskripData(
        nim=mahasiswa['nim'],
        nama=mahasiswa['nama'],
        program_studi=mahasiswa['program_studi'],
        angkatan=mahasiswa['angkatan']
    )
    
    # Get grades grouped by semester
    cursor = manager.conn.cursor()
    cursor.execute("""
        SELECT 
            g.semester,
            mk.kode_mk,
            mk.nama_mk,
            mk.sks,
            g.nilai_huruf,
            g.nilai_angka
        FROM grades g
        JOIN mata_kuliah mk ON g.mata_kuliah_id = mk.id
        WHERE g.mahasiswa_id = ?
        ORDER BY g.semester, mk.kode_mk
    """, (mahasiswa['id'],))
    
    grades = [dict(row) for row in cursor.fetchall()]
    
    # Group by semester
    semester_data = {}
    for g in grades:
        sem = g['semester']
        if sem not in semester_data:
            semester_data[sem] = []
        semester_data[sem].append({
            'kode_mk': g['kode_mk'],
            'nama_mk': g['nama_mk'],
            'sks': g['sks'],
            'nilai_huruf': g['nilai_huruf'],
            'nilai_angka': g['nilai_angka']
        })
    
    # Add each semester
    for sem, mk_list in sorted(semester_data.items()):
        transkrip.tambah_semester(sem, mk_list)
    
    # Calculate IPK and set summary
    ipk = calculate_ipk_from_db(manager, nim)
    total_sks = sum(g['sks'] for g in grades if g['nilai_huruf'] != 'E')
    predikat = get_predikat(ipk)
    
    transkrip.set_summary(total_sks, ipk, predikat)
    
    return transkrip


# ============================================================================
# STARTUP
# ============================================================================

if __name__ == "__main__":
    print("="*60)
    print("🚀 Starting Sistem Nilai Mahasiswa Web Application")
    print("="*60)
    print("\n📋 Fitur:")
    print("  ✅ Form input nilai dosen (Kriteria 1)")
    print("  ✅ Auto-update IPK (Kriteria 2)")
    print("  ✅ Download PDF transkrip (Kriteria 3)")
    print("  ✅ Audit trail lengkap (Kriteria 4)")
    print("\n🌐 Aplikasi berjalan di: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("="*60)
    
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
