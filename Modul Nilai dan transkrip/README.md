# Dokumentasi Fungsi calculate_ipk

## Ringkasan
Implementasi lengkap untuk menghitung IPK (Indeks Prestasi Kumulatif) mahasiswa dengan penanganan berbagai edge case sesuai ketentuan akademik.

## Aturan Perhitungan IPK

### Formula
```
IPK = Σ(SKS × Nilai Angka) / Σ(SKS)
```

### Ketentuan
1. **Hanya hitung MK yang lulus**: Nilai minimum D (nilai angka ≥ 1.0)
   - A = 4.0 (Lulus sempurna)
   - B = 3.0 (Lulus baik)
   - C = 2.0 (Lulus cukup)
   - D = 1.0 (Lulus minimum) ✓ Dihitung
   - E = 0.0 (Tidak lulus) ✗ Tidak dihitung

2. **MK yang diulang**: Ambil nilai tertinggi
   - Jika mahasiswa mengulang MK, hanya nilai terbaik yang diperhitungkan
   - SKS hanya dihitung satu kali (tidak digandakan)

3. **Edge case**: Mahasiswa semester 1 tanpa nilai
   - Return 0.0 jika belum ada nilai apapun
   - Berguna untuk semester pertama yang belum ada penilaian

## Struktur Kode

### Class Mahasiswa
```python
class Mahasiswa:
    def __init__(self, nama: str, semester: int)
    def tambah_nilai(self, matakuliah: str, sks: int, nilai_angka: float, nilai_huruf: str)
```

**Atribut:**
- `nama`: Nama mahasiswa (string)
- `semester`: Semester saat ini (1-8)
- `nilai_mk`: List nilai mata kuliah

### Fungsi Utama
```python
def calculate_ipk(mahasiswa: Mahasiswa) -> float
```

**Return**: IPK dalam format float (0.0-4.0), dibulatkan 2 desimal

### Fungsi Pendukung
```python
def nilai_huruf_to_angka(nilai_huruf: str) -> float
```

Melakukan konversi nilai huruf (A-E) ke nilai angka (4.0-0.0).

## Contoh Penggunaan

### Example 1: Mahasiswa dengan nilai sempurna
```python
mhs = Mahasiswa("Budi Santoso", 2)
mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
mhs.tambah_nilai("Struktur Data", 4, 4.0, "A")
mhs.tambah_nilai("Pemrograman", 3, 4.0, "A")

ipk = calculate_ipk(mhs)  # Output: 4.0
```

### Example 2: Mahasiswa dengan MK diulang
```python
mhs = Mahasiswa("Ani Wijaya", 4)
mhs.tambah_nilai("Algoritma", 3, 2.0, "C")  # Nilai pertama
mhs.tambah_nilai("Algoritma", 3, 4.0, "A")  # Diulang, nilai lebih baik
mhs.tambah_nilai("Struktur Data", 4, 3.0, "B")

ipk = calculate_ipk(mhs)  # Output: 3.43
# Perhitungan: (3×4.0 + 4×3.0) / (3+4) = 24/7 ≈ 3.43
```

### Example 3: Mahasiswa semester awal (belum ada nilai)
```python
mhs = Mahasiswa("Citra Baru", 1)
# Tidak ada nilai yang ditambahkan

ipk = calculate_ipk(mhs)  # Output: 0.0
```

### Example 4: Mahasiswa dengan nilai tidak lulus
```python
mhs = Mahasiswa("Doni Sebagian", 3)
mhs.tambah_nilai("Algoritma", 3, 4.0, "A")      # Lulus
mhs.tambah_nilai("Basis Data", 4, 0.0, "E")     # Tidak lulus (tidak dihitung)
mhs.tambah_nilai("Pemrograman", 3, 3.0, "B")    # Lulus

ipk = calculate_ipk(mhs)  # Output: 3.5
# Perhitungan: (3×4.0 + 3×3.0) / (3+3) = 21/6 = 3.5
# Basis Data (E) tidak dihitung karena tidak lulus
```

## Unit Test

Total: **18 unit test** yang mencakup:

### TestMahasiswa (2 tests)
- ✓ `test_init_mahasiswa`: Verifikasi inisialisasi class
- ✓ `test_tambah_nilai`: Verifikasi penambahan nilai

### TestNilaiHurofToAngka (7 tests)
- ✓ `test_konversi_a` sampai `test_konversi_e`: Konversi masing-masing huruf
- ✓ `test_konversi_lowercase`: Konversi dengan huruf kecil
- ✓ `test_konversi_invalid`: Handling nilai tidak valid

### TestCalculateIPK (6 tests) - REQUIRED TESTS
- ✓ **`test_ipk_sempurna_semua_a`**: Mahasiswa dengan nilai sempurna (semua A)
  - Expected: IPK = 4.0
- ✓ **`test_ipk_dengan_mk_diulang`**: Mahasiswa dengan MK yang diulang
  - Expected: IPK = 3.43 (menggunakan nilai tertinggi)
- ✓ **`test_ipk_semester_awal_belum_ada_nilai`**: Mahasiswa semester 1 tanpa nilai
  - Expected: IPK = 0.0
- ✓ `test_ipk_dengan_nilai_tidak_lulus`: Nilai E tidak dihitung
- ✓ `test_ipk_dengan_nilai_d_dihitung`: Nilai D tetap dihitung (lulus minimum)
- ✓ `test_ipk_kompleks_mix_nilai`: Perhitungan kompleks dengan berbagai skenario

### TestEdgeCases (3 tests)
- ✓ `test_single_mk_a`: Hanya satu MK bernilai A
- ✓ `test_all_mk_not_passed`: Semua MK tidak lulus
- ✓ `test_multiple_mk_diulang`: Multiple MK yang diulang

## Menjalankan Unit Test

```bash
python test_mahasiswa.py
```

**Output Sukses:**
```
Ran 18 tests in 0.012s
OK
```

## Fitur Implementasi

✅ **Formula IPK yang akurat**: Mengikuti standar akademik
✅ **Penanganan MK diulang**: Mengambil nilai tertinggi
✅ **Filtering nilai lulus**: Hanya E dan nilai ≥ D yang dihitung
✅ **Edge case handling**: Mahasiswa tanpa nilai return 0.0
✅ **Konversi nilai**: Dari huruf (A-E) ke angka (4.0-0.0)
✅ **Unit test lengkap**: 18 test case mencakup semua scenario
✅ **Dokumentasi**: Docstring lengkap di setiap function

## File Struktur

```
.
├── mahasiswa.py           # Implementasi fungsi calculate_ipk dan class Mahasiswa
├── test_mahasiswa.py      # Unit test lengkap
└── README.md              # Dokumentasi ini
```
