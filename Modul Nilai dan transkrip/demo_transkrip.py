"""
Demo: Generate Transkrip Akademik PDF
Mendemonstrasikan cara menggunakan transkrip_generator untuk membuat PDF transkrip.
"""

from transkrip_generator import (
    TranskripData,
    generate_transkrip_pdf,
    save_html_preview,
    get_predikat
)
from mahasiswa import Mahasiswa, calculate_ipk


def demo_transkrip_sederhana():
    """
    Demo 1: Generate transkrip sederhana dengan beberapa semester.
    """
    print("\n" + "="*80)
    print("DEMO 1: Transkrip Sederhana (IPK Sempurna)")
    print("="*80)
    
    # Buat data transkrip
    transkrip = TranskripData(
        nim="2106123456",
        nama="Budi Santoso",
        program_studi="Ilmu Komputer",
        angkatan="2021",
        fakultas="Fakultas Ilmu Komputer",
        universitas="Universitas Indonesia"
    )
    
    # Semester 1
    semester_1 = [
        {
            'kode_mk': 'CS1001',
            'nama_mk': 'Pengantar Ilmu Komputer',
            'sks': 3,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
        {
            'kode_mk': 'CS1002',
            'nama_mk': 'Matematika Diskrit',
            'sks': 4,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
        {
            'kode_mk': 'CS1003',
            'nama_mk': 'Dasar-Dasar Pemrograman',
            'sks': 4,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
    ]
    transkrip.tambah_semester(1, semester_1)
    
    # Semester 2
    semester_2 = [
        {
            'kode_mk': 'CS1004',
            'nama_mk': 'Algoritma dan Struktur Data',
            'sks': 4,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
        {
            'kode_mk': 'CS1005',
            'nama_mk': 'Sistem Basis Data',
            'sks': 3,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
        {
            'kode_mk': 'CS1006',
            'nama_mk': 'Pemrograman Berorientasi Objek',
            'sks': 4,
            'nilai_huruf': 'A',
            'nilai_angka': 4.0
        },
    ]
    transkrip.tambah_semester(2, semester_2)
    
    # Hitung summary
    total_sks = 22
    ipk = 4.0
    predikat = get_predikat(ipk)
    
    transkrip.set_summary(total_sks, ipk, predikat)
    
    # Generate PDF
    output_pdf = "transkrip_budi_santoso.pdf"
    output_html = "transkrip_budi_santoso.html"
    
    print(f"\nGenerating transkrip untuk {transkrip.nama}...")
    print(f"NIM: {transkrip.nim}")
    print(f"Program Studi: {transkrip.program_studi}")
    print(f"Total SKS: {total_sks}")
    print(f"IPK: {ipk:.2f}")
    print(f"Predikat: {predikat}")
    
    # Save HTML preview
    if save_html_preview(transkrip, output_html):
        print(f"\n✓ HTML preview saved: {output_html}")
    
    # Generate PDF
    if generate_transkrip_pdf(transkrip, output_pdf, use_weasyprint=False):
        print(f"✓ Transkrip generated successfully!")
        print(f"  Output: {output_pdf} (atau {output_html} jika WeasyPrint tidak tersedia)")
    else:
        print(f"✗ Failed to generate transkrip")


def demo_transkrip_lengkap():
    """
    Demo 2: Transkrip lengkap dengan berbagai nilai.
    """
    print("\n" + "="*80)
    print("DEMO 2: Transkrip Lengkap dengan Berbagai Nilai")
    print("="*80)
    
    # Buat data transkrip
    transkrip = TranskripData(
        nim="2106789012",
        nama="Siti Nurhaliza Putri",
        program_studi="Sistem Informasi",
        angkatan="2021",
        fakultas="Fakultas Ilmu Komputer",
        universitas="Universitas Indonesia"
    )
    
    # Semester 1
    semester_1 = [
        {'kode_mk': 'SI1001', 'nama_mk': 'Pengantar Sistem Informasi', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI1002', 'nama_mk': 'Matematika Dasar', 'sks': 4, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'SI1003', 'nama_mk': 'Algoritma Pemrograman', 'sks': 4, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI1004', 'nama_mk': 'Bahasa Inggris', 'sks': 2, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
    ]
    transkrip.tambah_semester(1, semester_1)
    
    # Semester 2
    semester_2 = [
        {'kode_mk': 'SI1005', 'nama_mk': 'Struktur Data', 'sks': 4, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI1006', 'nama_mk': 'Basis Data', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI1007', 'nama_mk': 'Statistika', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'SI1008', 'nama_mk': 'Sistem Operasi', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
    ]
    transkrip.tambah_semester(2, semester_2)
    
    # Semester 3
    semester_3 = [
        {'kode_mk': 'SI2001', 'nama_mk': 'Analisis dan Perancangan SI', 'sks': 4, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI2002', 'nama_mk': 'Pemrograman Web', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI2003', 'nama_mk': 'Jaringan Komputer', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'SI2004', 'nama_mk': 'Manajemen Proyek TI', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
    ]
    transkrip.tambah_semester(3, semester_3)
    
    # Semester 4
    semester_4 = [
        {'kode_mk': 'SI2005', 'nama_mk': 'Sistem Enterprise', 'sks': 4, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI2006', 'nama_mk': 'Data Mining', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'SI2007', 'nama_mk': 'Keamanan Informasi', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'SI2008', 'nama_mk': 'E-Business', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
    ]
    transkrip.tambah_semester(4, semester_4)
    
    # Hitung summary
    total_sks = 52
    ipk = 3.58
    predikat = get_predikat(ipk)
    
    transkrip.set_summary(total_sks, ipk, predikat)
    
    # Generate files
    output_pdf = "transkrip_siti_nurhaliza.pdf"
    output_html = "transkrip_siti_nurhaliza.html"
    
    print(f"\nGenerating transkrip untuk {transkrip.nama}...")
    print(f"NIM: {transkrip.nim}")
    print(f"Program Studi: {transkrip.program_studi}")
    print(f"Total SKS: {total_sks}")
    print(f"IPK: {ipk:.2f}")
    print(f"Predikat: {predikat}")
    
    # Save HTML preview
    if save_html_preview(transkrip, output_html):
        print(f"\n✓ HTML preview saved: {output_html}")
    
    # Generate PDF
    if generate_transkrip_pdf(transkrip, output_pdf, use_weasyprint=False):
        print(f"✓ Transkrip generated successfully!")
        print(f"  Output: {output_pdf} (atau {output_html} jika WeasyPrint tidak tersedia)")


def demo_integrasi_dengan_ipk():
    """
    Demo 3: Integrasi dengan fungsi calculate_ipk dari mahasiswa.py
    """
    print("\n" + "="*80)
    print("DEMO 3: Integrasi dengan calculate_ipk()")
    print("="*80)
    
    # Buat object mahasiswa
    mhs = Mahasiswa("Ahmad Rizki", 5)
    
    # Tambah nilai semester 1
    mhs.tambah_nilai("Algoritma", 3, 3.5, "A-")
    mhs.tambah_nilai("Matematika", 4, 3.0, "B")
    mhs.tambah_nilai("Fisika", 3, 2.5, "C+")
    
    # Hitung IPK
    ipk = calculate_ipk(mhs)
    total_sks = sum(mk['sks'] for mk in mhs.nilai_mk if mk['nilai_angka'] >= 1.0)
    predikat = get_predikat(ipk)
    
    print(f"\nData Mahasiswa:")
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"Jumlah MK: {len(mhs.nilai_mk)}")
    print(f"Total SKS: {total_sks}")
    print(f"IPK: {ipk:.2f}")
    print(f"Predikat: {predikat}")
    
    # Buat transkrip
    transkrip = TranskripData(
        nim="2106345678",
        nama=mhs.nama,
        program_studi="Teknik Komputer",
        angkatan="2021"
    )
    
    # Convert data mahasiswa ke format transkrip
    semester_data = []
    for mk in mhs.nilai_mk:
        semester_data.append({
            'kode_mk': 'TK' + str(hash(mk['matakuliah']) % 10000).zfill(4),
            'nama_mk': mk['matakuliah'],
            'sks': mk['sks'],
            'nilai_huruf': mk['nilai_huruf'],
            'nilai_angka': mk['nilai_angka']
        })
    
    transkrip.tambah_semester(1, semester_data)
    transkrip.set_summary(total_sks, ipk, predikat)
    
    # Generate
    output_html = "transkrip_ahmad_rizki.html"
    if save_html_preview(transkrip, output_html):
        print(f"\n✓ Transkrip generated: {output_html}")
        print(f"  Buka file HTML untuk melihat preview")


def demo_transkrip_dengan_retake():
    """
    Demo 4: Transkrip dengan mata kuliah yang diulang.
    """
    print("\n" + "="*80)
    print("DEMO 4: Transkrip dengan Mata Kuliah Diulang")
    print("="*80)
    
    transkrip = TranskripData(
        nim="2106111222",
        nama="Dewi Lestari",
        program_studi="Teknik Informatika",
        angkatan="2020"
    )
    
    # Semester 1 (ada nilai jelek)
    semester_1 = [
        {'kode_mk': 'TI1001', 'nama_mk': 'Kalkulus I', 'sks': 4, 'nilai_huruf': 'C', 'nilai_angka': 2.0},
        {'kode_mk': 'TI1002', 'nama_mk': 'Pemrograman Dasar', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'TI1003', 'nama_mk': 'Logika Informatika', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
    ]
    transkrip.tambah_semester(1, semester_1)
    
    # Semester 2
    semester_2 = [
        {'kode_mk': 'TI1004', 'nama_mk': 'Struktur Data', 'sks': 4, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
        {'kode_mk': 'TI1005', 'nama_mk': 'Sistem Digital', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'TI1006', 'nama_mk': 'Aljabar Linear', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
    ]
    transkrip.tambah_semester(2, semester_2)
    
    # Semester 3 (mengulang Kalkulus I)
    semester_3 = [
        {'kode_mk': 'TI1001', 'nama_mk': 'Kalkulus I (Retake)', 'sks': 4, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'TI2001', 'nama_mk': 'Basis Data', 'sks': 3, 'nilai_huruf': 'A', 'nilai_angka': 4.0},
        {'kode_mk': 'TI2002', 'nama_mk': 'Sistem Operasi', 'sks': 3, 'nilai_huruf': 'B', 'nilai_angka': 3.0},
    ]
    transkrip.tambah_semester(3, semester_3)
    
    print("\nCatatan: Kalkulus I diulang di semester 3")
    print("  Semester 1: Nilai C (2.0)")
    print("  Semester 3: Nilai A (4.0) - Nilai ini yang dihitung dalam IPK")
    
    # Hitung summary (dengan nilai terbaik)
    total_sks = 30  # Total unique SKS
    ipk = 3.47  # Dengan nilai A untuk Kalkulus I
    predikat = get_predikat(ipk)
    
    transkrip.set_summary(total_sks, ipk, predikat)
    
    # Generate
    output_html = "transkrip_dewi_lestari.html"
    if save_html_preview(transkrip, output_html):
        print(f"\n✓ Transkrip generated: {output_html}")
        print(f"Total SKS: {total_sks}")
        print(f"IPK: {ipk:.2f}")
        print(f"Predikat: {predikat}")


def main():
    """
    Menjalankan semua demo.
    """
    print("\n" + "█"*80)
    print("█" + " "*78 + "█")
    print("█" + "  DEMO: GENERATOR TRANSKRIP AKADEMIK PDF".center(78) + "█")
    print("█" + " "*78 + "█")
    print("█"*80)
    
    try:
        # Demo 1: Transkrip sederhana
        demo_transkrip_sederhana()
        
        # Demo 2: Transkrip lengkap
        demo_transkrip_lengkap()
        
        # Demo 3: Integrasi dengan IPK
        demo_integrasi_dengan_ipk()
        
        # Demo 4: Transkrip dengan retake
        demo_transkrip_dengan_retake()
        
        print("\n" + "="*80)
        print("SEMUA DEMO SELESAI")
        print("="*80)
        print("\nFile-file yang dihasilkan:")
        print("  1. transkrip_budi_santoso.html")
        print("  2. transkrip_siti_nurhaliza.html")
        print("  3. transkrip_ahmad_rizki.html")
        print("  4. transkrip_dewi_lestari.html")
        print("\nCatatan:")
        print("  • Buka file HTML di browser untuk melihat preview")
        print("  • Gunakan Print to PDF dari browser untuk membuat PDF")
        print("  • Atau install WeasyPrint: pip install weasyprint")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
