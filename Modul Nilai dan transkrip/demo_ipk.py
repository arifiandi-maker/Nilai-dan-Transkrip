"""
Contoh penggunaan fungsi calculate_ipk.
Mendemonstrasikan berbagai skenario penggunaan.
"""

from mahasiswa import Mahasiswa, calculate_ipk


def demo_ipk_sempurna():
    """Demo: Mahasiswa dengan IPK sempurna (semua A)."""
    print("\n" + "="*60)
    print("DEMO 1: Mahasiswa dengan IPK Sempurna (Semua A)")
    print("="*60)
    
    mhs = Mahasiswa("Budi Santoso", 3)
    mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
    mhs.tambah_nilai("Struktur Data", 4, 4.0, "A")
    mhs.tambah_nilai("Basis Data", 3, 4.0, "A")
    
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"\nNilai Mata Kuliah:")
    total_sks = 0
    total_bobot = 0
    for mk in mhs.nilai_mk:
        print(f"  - {mk['matakuliah']}: {mk['sks']} SKS, Nilai {mk['nilai_huruf']} ({mk['nilai_angka']})")
        total_sks += mk['sks']
        total_bobot += mk['sks'] * mk['nilai_angka']
    
    ipk = calculate_ipk(mhs)
    print(f"\nTotal SKS: {total_sks}")
    print(f"Total Bobot (SKS × Nilai): {total_bobot}")
    print(f"IPK = {total_bobot} / {total_sks} = {ipk}")


def demo_ipk_dengan_ulangan():
    """Demo: Mahasiswa dengan mata kuliah yang diulang."""
    print("\n" + "="*60)
    print("DEMO 2: Mahasiswa dengan Mata Kuliah Diulang")
    print("="*60)
    
    mhs = Mahasiswa("Ani Wijaya", 4)
    mhs.tambah_nilai("Algoritma", 3, 2.0, "C")  # Nilai pertama
    mhs.tambah_nilai("Algoritma", 3, 3.5, "A-")  # Diulang, nilai lebih baik
    mhs.tambah_nilai("Struktur Data", 4, 3.0, "B")
    mhs.tambah_nilai("Pemrograman", 3, 2.5, "C+")
    
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"\nRiwayat Nilai:")
    for i, mk in enumerate(mhs.nilai_mk, 1):
        print(f"  {i}. {mk['matakuliah']}: {mk['sks']} SKS, Nilai {mk['nilai_huruf']} ({mk['nilai_angka']})")
    
    print(f"\nCatatan: Algoritma diambil 2 kali (diulang)")
    print(f"Sistem akan mengambil nilai tertinggi: 3.5")
    
    ipk = calculate_ipk(mhs)
    # Perhitungan: Ambil nilai tertinggi Algoritma = 3.5
    # (3×3.5 + 4×3.0 + 3×2.5) / (3+4+3)
    # = (10.5 + 12 + 7.5) / 10 = 30 / 10 = 3.0
    print(f"\nIPK = {ipk}")


def demo_ipk_semester_awal():
    """Demo: Mahasiswa semester 1 belum ada nilai."""
    print("\n" + "="*60)
    print("DEMO 3: Mahasiswa Semester 1 Belum Ada Nilai")
    print("="*60)
    
    mhs = Mahasiswa("Citra Baru", 1)
    # Tidak ada nilai yang ditambahkan
    
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"Jumlah Mata Kuliah: {len(mhs.nilai_mk)}")
    
    ipk = calculate_ipk(mhs)
    print(f"\nKarena belum ada nilai, IPK = {ipk}")
    print("(Edge case handling untuk mahasiswa baru)")


def demo_ipk_dengan_tidak_lulus():
    """Demo: Mahasiswa dengan beberapa nilai tidak lulus."""
    print("\n" + "="*60)
    print("DEMO 4: Mahasiswa dengan Nilai Tidak Lulus")
    print("="*60)
    
    mhs = Mahasiswa("Doni Sebagian", 3)
    mhs.tambah_nilai("Algoritma", 3, 4.0, "A")       # Lulus
    mhs.tambah_nilai("Basis Data", 4, 0.0, "E")      # Tidak lulus
    mhs.tambah_nilai("Pemrograman", 3, 3.0, "B")     # Lulus
    mhs.tambah_nilai("Web Development", 2, 0.5, "E") # Tidak lulus
    
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"\nNilai Mata Kuliah:")
    
    lulus = []
    tidak_lulus = []
    
    for mk in mhs.nilai_mk:
        status = "✓ LULUS" if mk['nilai_angka'] >= 1.0 else "✗ TIDAK LULUS"
        print(f"  - {mk['matakuliah']}: {mk['sks']} SKS, Nilai {mk['nilai_huruf']} ({mk['nilai_angka']}) {status}")
        
        if mk['nilai_angka'] >= 1.0:
            lulus.append(mk)
        else:
            tidak_lulus.append(mk)
    
    print(f"\nRingkasan:")
    print(f"  Mata Kuliah Lulus: {len(lulus)}")
    print(f"  Mata Kuliah Tidak Lulus: {len(tidak_lulus)}")
    
    total_sks_lulus = sum(mk['sks'] for mk in lulus)
    total_bobot_lulus = sum(mk['sks'] * mk['nilai_angka'] for mk in lulus)
    
    print(f"\nPerhitungan IPK (hanya MK yang lulus):")
    print(f"  Total SKS (lulus): {total_sks_lulus}")
    print(f"  Total Bobot: {total_bobot_lulus}")
    
    ipk = calculate_ipk(mhs)
    print(f"  IPK = {total_bobot_lulus} / {total_sks_lulus} = {ipk}")


def demo_ipk_kompleks():
    """Demo: Perhitungan IPK yang kompleks."""
    print("\n" + "="*60)
    print("DEMO 5: Perhitungan IPK Kompleks (Mixed Scenario)")
    print("="*60)
    
    mhs = Mahasiswa("Farah Kompleks", 5)
    
    # Scenario: MK diulang, ada yang tidak lulus, berbagai nilai
    mhs.tambah_nilai("Algoritma", 3, 2.5, "C+")      # Nilai pertama
    mhs.tambah_nilai("Algoritma", 3, 4.0, "A")       # Diulang (ambil ini)
    mhs.tambah_nilai("Struktur Data", 4, 2.0, "C")   # Lulus
    mhs.tambah_nilai("Basis Data", 3, 0.0, "E")      # Tidak lulus (skip)
    mhs.tambah_nilai("Pemrograman", 2, 3.0, "B")     # Lulus
    mhs.tambah_nilai("Web Dev", 3, 1.0, "D")         # Lulus minimum
    
    print(f"Nama: {mhs.nama}")
    print(f"Semester: {mhs.semester}")
    print(f"\nRiwayat Nilai:")
    
    for i, mk in enumerate(mhs.nilai_mk, 1):
        status = "✓" if mk['nilai_angka'] >= 1.0 else "✗"
        print(f"  {i}. {mk['matakuliah']}: {mk['sks']} SKS, Nilai {mk['nilai_huruf']} ({mk['nilai_angka']}) {status}")
    
    print(f"\nProses Perhitungan:")
    print(f"  1. Ambil nilai tertinggi untuk setiap MK yang diulang")
    print(f"     - Algoritma: 2.5 → 4.0 (tertinggi)")
    print(f"  2. Filter hanya MK yang lulus (nilai ≥ 1.0)")
    print(f"  3. Hitung: IPK = Σ(SKS × Nilai) / Σ(SKS)")
    
    print(f"\nMK yang Dihitung (Lulus):")
    print(f"  - Algoritma: 3 × 4.0 = 12.0")
    print(f"  - Struktur Data: 4 × 2.0 = 8.0")
    print(f"  - Pemrograman: 2 × 3.0 = 6.0")
    print(f"  - Web Dev: 3 × 1.0 = 3.0")
    print(f"  ────────────────────────────")
    print(f"  Total: 29.0 / 12 SKS")
    
    ipk = calculate_ipk(mhs)
    print(f"\nIPK = {ipk}")


def main():
    """Menjalankan semua demo."""
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█" + "  DEMONSTRASI FUNGSI CALCULATE_IPK".center(58) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    try:
        demo_ipk_sempurna()
        demo_ipk_dengan_ulangan()
        demo_ipk_semester_awal()
        demo_ipk_dengan_tidak_lulus()
        demo_ipk_kompleks()
        
        print("\n" + "="*60)
        print("SEMUA DEMO SELESAI")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
