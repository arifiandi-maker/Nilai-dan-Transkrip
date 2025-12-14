"""
QUICK START GUIDE - Fungsi calculate_ipk

Panduan cepat untuk menggunakan fungsi calculate_ipk
"""

# ============================================================================
# 1. IMPORT DAN SETUP BASIC
# ============================================================================

from mahasiswa import Mahasiswa, calculate_ipk

# Buat object mahasiswa baru
mhs = Mahasiswa(nama="Andi Kurniawan", semester=3)

# ============================================================================
# 2. TAMBAH NILAI MATA KULIAH
# ============================================================================

mhs.tambah_nilai(
    matakuliah="Algoritma",
    sks=3,
    nilai_angka=3.5,
    nilai_huruf="A-"
)

mhs.tambah_nilai(
    matakuliah="Struktur Data",
    sks=4,
    nilai_angka=3.0,
    nilai_huruf="B"
)

mhs.tambah_nilai(
    matakuliah="Pemrograman",
    sks=3,
    nilai_angka=2.5,
    nilai_huruf="C+"
)

# ============================================================================
# 3. HITUNG IPK
# ============================================================================

ipk = calculate_ipk(mhs)

print(f"Nama: {mhs.nama}")
print(f"Semester: {mhs.semester}")
print(f"IPK: {ipk}")

# Output:
# Nama: Andi Kurniawan
# Semester: 3
# IPK: 3.0

# ============================================================================
# 4. CONTOH KASUS KHUSUS
# ============================================================================

# ---- KASUS 1: Mahasiswa dengan MK diulang ----

print("\n" + "="*60)
print("KASUS 1: MK DIULANG")
print("="*60)

mhs1 = Mahasiswa("Budi Perbaikan", 4)
mhs1.tambah_nilai("Algoritma", 3, 2.0, "C")   # Nilai pertama
mhs1.tambah_nilai("Algoritma", 3, 4.0, "A")   # Diulang (nilai lebih baik)
mhs1.tambah_nilai("Struktur Data", 4, 3.0, "B")

ipk1 = calculate_ipk(mhs1)
print(f"IPK: {ipk1}")
# Sistem otomatis mengambil nilai tertinggi Algoritma (4.0)
# IPK = (3×4.0 + 4×3.0) / (3+4) = 24/7 ≈ 3.43


# ---- KASUS 2: Ada nilai yang tidak lulus ----

print("\n" + "="*60)
print("KASUS 2: ADA NILAI TIDAK LULUS (E)")
print("="*60)

mhs2 = Mahasiswa("Citra Belajar", 3)
mhs2.tambah_nilai("Algoritma", 3, 4.0, "A")       # Lulus
mhs2.tambah_nilai("Basis Data", 4, 0.0, "E")      # Tidak lulus (diabaikan)
mhs2.tambah_nilai("Pemrograman", 3, 3.0, "B")     # Lulus

ipk2 = calculate_ipk(mhs2)
print(f"IPK: {ipk2}")
# Basis Data (E) tidak dihitung karena nilai < 1.0
# IPK = (3×4.0 + 3×3.0) / (3+3) = 21/6 = 3.5


# ---- KASUS 3: Mahasiswa baru tanpa nilai ----

print("\n" + "="*60)
print("KASUS 3: MAHASISWA BARU (BELUM ADA NILAI)")
print("="*60)

mhs3 = Mahasiswa("Doni Baru", 1)
# Tidak ada nilai yang ditambahkan

ipk3 = calculate_ipk(mhs3)
print(f"IPK: {ipk3}")
# Output: 0.0 (edge case handling)


# ============================================================================
# 5. KONVERSI NILAI HURUF OTOMATIS
# ============================================================================

print("\n" + "="*60)
print("KONVERSI NILAI HURUF")
print("="*60)

from mahasiswa import nilai_huruf_to_angka

print(f"A = {nilai_huruf_to_angka('A')}")    # 4.0
print(f"B = {nilai_huruf_to_angka('B')}")    # 3.0
print(f"C = {nilai_huruf_to_angka('C')}")    # 2.0
print(f"D = {nilai_huruf_to_angka('D')}")    # 1.0
print(f"E = {nilai_huruf_to_angka('E')}")    # 0.0

# ============================================================================
# 6. CONTOH LENGKAP DENGAN OUTPUT
# ============================================================================

print("\n" + "="*60)
print("CONTOH LENGKAP: PERHITUNGAN DETAIL")
print("="*60)

mhs_detail = Mahasiswa("Eka Mahasiswa", 4)

# Tambah beberapa nilai
data_nilai = [
    ("Algoritma", 3, 3.5, "A-"),
    ("Struktur Data", 4, 3.0, "B"),
    ("Basis Data", 3, 2.0, "C"),
    ("Pemrograman", 2, 3.0, "B"),
]

for mk, sks, nilai, huruf in data_nilai:
    mhs_detail.tambah_nilai(mk, sks, nilai, huruf)

# Tampilkan detail
print(f"\nMahasiswa: {mhs_detail.nama}")
print(f"Semester: {mhs_detail.semester}")
print(f"\nNilai Mata Kuliah:")
print("-" * 60)
print(f"{'Mata Kuliah':<25} {'SKS':<5} {'Nilai':<8} {'Bobot':<10}")
print("-" * 60)

total_bobot = 0
total_sks = 0

for mk_data in mhs_detail.nilai_mk:
    mk_name = mk_data['matakuliah']
    sks = mk_data['sks']
    nilai = mk_data['nilai_angka']
    bobot = sks * nilai
    
    print(f"{mk_name:<25} {sks:<5} {nilai:<8} {bobot:<10.2f}")
    
    total_bobot += bobot
    total_sks += sks

print("-" * 60)
print(f"{'TOTAL':<25} {total_sks:<5} {'':<8} {total_bobot:<10.2f}")
print("-" * 60)

ipk_detail = calculate_ipk(mhs_detail)
print(f"\nIPK = {total_bobot:.2f} / {total_sks} = {ipk_detail}")


# ============================================================================
# 7. TIPS DAN TRIK
# ============================================================================

"""
TIPS MENGGUNAKAN FUNGSI calculate_ipk:

1. Pastikan nilai_angka sesuai dengan range 0.0 - 4.0
   ✓ BENAR: nilai_angka=3.5, nilai_huruf="A-"
   ✗ SALAH: nilai_angka=85, nilai_huruf="A"

2. Jika ada MK yang diambil berkali-kali:
   - Tambahkan semua nilai ke dalam list
   - Sistem akan otomatis mengambil nilai tertinggi
   - SKS hanya dihitung satu kali

3. MK dengan nilai E (0.0) atau nilai < 1.0:
   - Tidak akan dihitung dalam IPK
   - Tidak mempengaruhi total SKS yang dihitung

4. Untuk mahasiswa baru tanpa nilai:
   - IPK akan return 0.0 (bukan error)
   - Ini adalah behavior yang normal dan expected

5. Hasil IPK selalu dibulatkan ke 2 desimal:
   - 3.154 → 3.15
   - 3.156 → 3.16

6. Mengakses data mahasiswa:
   print(mhs.nama)           # Nama
   print(mhs.semester)       # Semester
   print(mhs.nilai_mk)       # List semua nilai
   print(len(mhs.nilai_mk))  # Jumlah entri nilai
"""


# ============================================================================
# 8. ERROR HANDLING
# ============================================================================

print("\n" + "="*60)
print("ERROR HANDLING")
print("="*60)

try:
    # Ini akan raise ValueError
    nilai_huruf_to_angka("F")  # F bukan grade yang valid
except ValueError as e:
    print(f"Error: {e}")
    # Output: Error: Nilai huruf 'F' tidak valid

# ============================================================================
# 9. RUNNING TESTS
# ============================================================================

"""
Untuk menjalankan unit test:

Dari command line:
$ python test_mahasiswa.py

Expected output:
Ran 18 tests in 0.012s
OK

Ini akan menjalankan semua 18 unit test dan memverifikasi
bahwa fungsi calculate_ipk bekerja dengan benar di berbagai scenario.
"""

# ============================================================================
# 10. NEXT STEPS
# ============================================================================

"""
Untuk pembelajaran lebih lanjut:

1. Baca file README.md untuk overview umum
2. Baca file DOKUMENTASI_TEKNIS.md untuk detail algoritma
3. Lihat test_mahasiswa.py untuk contoh testing
4. Jalankan demo_ipk.py untuk demo interaktif
5. Sesuaikan code sesuai kebutuhan Anda

Dokumentasi lengkap tersedia di folder ini.
"""

print("\n✅ Quick Start Guide Complete!")
print("Silakan coba contoh-contoh di atas.")
