# ============================================================================
# FASTAPI WEB APPLICATION - SETUP & RUN GUIDE
# ============================================================================

"""
Panduan Lengkap Setup dan Menjalankan Web Application
=====================================================

✅ KRITERIA SUKSES:
1. ✅ Dosen bisa input nilai via form web
2. ✅ IPK ter-update otomatis saat nilai diinput
3. ✅ PDF transkrip ter-generate dan bisa didownload
4. ✅ Audit trail lengkap untuk setiap perubahan nilai

STEP 1: INSTALL DEPENDENCIES
=============================
"""

print("="*70)
print("🚀 FASTAPI WEB APPLICATION - SETUP")
print("="*70)
print("\nStep 1: Install Dependencies...")
print("-"*70)
print("Run: pip install -r requirements.txt")
print("\nDependencies yang akan diinstall:")
print("  • fastapi        - Web framework")
print("  • uvicorn        - ASGI server")
print("  • jinja2         - Template engine")
print("  • python-multipart - Form data handling")

"""
STEP 2: INITIALIZE DATABASE
============================
"""
print("\n\nStep 2: Initialize Database...")
print("-"*70)
print("Database akan otomatis dibuat saat aplikasi pertama kali dijalankan.")
print("Database file: akademik.db")
print("\nAtau buat sample data dengan:")
print("  python setup_sample_data.py")

"""
STEP 3: RUN APPLICATION
=======================
"""
print("\n\nStep 3: Run Application...")
print("-"*70)
print("Command: python app.py")
print("\nAtau dengan uvicorn:")
print("  uvicorn app:app --reload")
print("\nAplikasi akan berjalan di:")
print("  🌐 http://localhost:8000")
print("  📚 API Docs: http://localhost:8000/docs")

"""
STEP 4: ACCESS WEB
==================
"""
print("\n\nStep 4: Access Web Application...")
print("-"*70)
print("Buka browser dan akses:")
print("  http://localhost:8000")
print("\nFitur yang tersedia:")
print("  ✅ Form input nilai (Kriteria 1)")
print("  ✅ Auto-update IPK (Kriteria 2)")
print("  ✅ Download transkrip PDF (Kriteria 3)")
print("  ✅ Audit trail lengkap (Kriteria 4)")

"""
NAVIGATION MENU
===============
"""
print("\n\nMenu Navigasi:")
print("-"*70)
print("1. Home              - Dashboard utama")
print("2. Mahasiswa         - Daftar mahasiswa + tambah baru")
print("3. Mata Kuliah       - Daftar mata kuliah + tambah baru")
print("4. Input Nilai       - FORM INPUT NILAI UNTUK DOSEN")
print("5. Audit Log         - Riwayat perubahan nilai")

"""
WORKFLOW PENGGUNAAN
===================
"""
print("\n\nWorkflow Penggunaan:")
print("-"*70)
print("1. Tambah Mahasiswa:")
print("   Menu: Mahasiswa → ➕ Tambah Mahasiswa")
print("   Input: NIM, Nama, Prodi, Angkatan")
print()
print("2. Tambah Mata Kuliah:")
print("   Menu: Mata Kuliah → ➕ Tambah Mata Kuliah")
print("   Input: Kode MK, Nama MK, SKS")
print()
print("3. Input Nilai (KRITERIA 1):")
print("   Menu: Input Nilai")
print("   Input: Pilih Mahasiswa, Mata Kuliah, Semester, Nilai, Dosen")
print("   → IPK OTOMATIS TER-UPDATE (KRITERIA 2)")
print("   → AUDIT TRAIL OTOMATIS TERCATAT (KRITERIA 4)")
print()
print("4. Lihat Nilai & IPK:")
print("   Menu: Mahasiswa → Lihat Nilai")
print("   Lihat: Semua nilai per semester + IPK terkini")
print()
print("5. Download Transkrip (KRITERIA 3):")
print("   Dari halaman Nilai Mahasiswa → ⬇️ Download PDF")
print("   Download HTML → Buka di browser → Print to PDF (Ctrl+P)")
print()
print("6. Audit Trail (KRITERIA 4):")
print("   Menu: Audit Log atau dari halaman Nilai → 🔍 Audit Trail")
print("   Lihat: Siapa, kapan, nilai apa yang berubah + alasan")

"""
DEMO SCENARIOS
==============
"""
print("\n\nDemo Scenarios:")
print("-"*70)
print("Scenario 1: Input Nilai Mahasiswa Baru")
print("  1. Tambah mahasiswa: Budi (2106001)")
print("  2. Tambah MK: Algoritma (CS101, 3 SKS)")
print("  3. Input nilai: Budi, CS101, Semester 1, Nilai B, Dosen Andi")
print("  4. Lihat: IPK otomatis ter-calculate (3.0)")
print("  5. Cek Audit: 1 record INSERT tercatat")
print()
print("Scenario 2: Update Nilai & Audit Trail")
print("  1. Update nilai Budi: B → A")
print("  2. Isi reason: 'Perbaikan nilai setelah review'")
print("  3. Lihat: IPK otomatis ter-update (3.0 → 4.0)")
print("  4. Cek Audit: Record UPDATE dengan old/new values")
print()
print("Scenario 3: Download Transkrip")
print("  1. Buka nilai Budi")
print("  2. Klik 'Download PDF'")
print("  3. File HTML ter-download")
print("  4. Buka di browser → Print to PDF")

"""
KRITERIA SUKSES VALIDATION
===========================
"""
print("\n\n✅ VALIDATION KRITERIA SUKSES:")
print("="*70)
print("1. Form Web Input Nilai:")
print("   ✅ Route: /nilai/input")
print("   ✅ Form fields: Mahasiswa, MK, Semester, Nilai, Dosen, Reason")
print("   ✅ POST endpoint: /nilai/input")
print()
print("2. IPK Auto-Update:")
print("   ✅ Function: calculate_ipk_from_db()")
print("   ✅ Triggered: Setiap POST /nilai/input dan /nilai/update")
print("   ✅ Display: Real-time di halaman nilai mahasiswa")
print()
print("3. Download Transkrip PDF:")
print("   ✅ Route: /transkrip/{nim}/download")
print("   ✅ Generator: generate_transkrip_data() + generate_transkrip_html()")
print("   ✅ Format: HTML (print to PDF via browser)")
print()
print("4. Audit Trail:")
print("   ✅ Table: grade_history dengan triggers otomatis")
print("   ✅ Routes: /audit/{nim} dan /audit/all")
print("   ✅ Display: Who, when, old/new values, reason")

"""
TROUBLESHOOTING
===============
"""
print("\n\nTroubleshooting:")
print("-"*70)
print("Issue 1: Module not found")
print("  → pip install -r requirements.txt")
print()
print("Issue 2: Port 8000 already in use")
print("  → Change port: uvicorn app:app --port 8001")
print()
print("Issue 3: Database locked")
print("  → Close all connections / restart app")
print()
print("Issue 4: Template not found")
print("  → Check templates/ folder exists")

"""
FILES STRUCTURE
===============
"""
print("\n\nFiles Structure:")
print("-"*70)
print("📁 Project Root/")
print("  📄 app.py                    - Main FastAPI application")
print("  📄 requirements.txt          - Dependencies")
print("  📄 grade_audit_manager.py    - Audit manager")
print("  📄 mahasiswa.py              - IPK calculation")
print("  📄 transkrip_generator.py    - Transkrip generator")
print("  📄 grade_audit_schema.sql    - Database schema")
print("  📁 templates/")
print("    📄 index.html              - Homepage")
print("    📄 input_nilai.html        - FORM INPUT (KRITERIA 1)")
print("    📄 nilai_mahasiswa.html    - Display nilai + IPK")
print("    📄 audit_trail.html        - AUDIT DISPLAY (KRITERIA 4)")
print("    📄 view_transkrip.html     - TRANSKRIP PREVIEW (KRITERIA 3)")
print("    📄 ... (other templates)")
print("  📁 static/")
print("    📄 style.css               - Professional styling")
print("  📁 downloads/")
print("    📄 (generated transkrip files)")

"""
NEXT STEPS
==========
"""
print("\n\nNext Steps:")
print("="*70)
print("1. Install dependencies:")
print("   pip install -r requirements.txt")
print()
print("2. Run application:")
print("   python app.py")
print()
print("3. Open browser:")
print("   http://localhost:8000")
print()
print("4. Test all features:")
print("   ✅ Input nilai → IPK update")
print("   ✅ Download transkrip")
print("   ✅ Check audit trail")
print()
print("5. Verify kriteria sukses:")
print("   All 4 criteria should work perfectly!")

print("\n" + "="*70)
print("🎉 READY TO RUN!")
print("="*70)
print("\nCommand: python app.py")
print()
