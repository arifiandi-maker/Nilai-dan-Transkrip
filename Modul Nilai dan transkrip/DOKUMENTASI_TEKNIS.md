"""
DOKUMENTASI TEKNIS DAN PENJELASAN ALGORITMA

Fungsi: calculate_ipk(mahasiswa: Mahasiswa) -> float
Deskripsi: Menghitung IPK mahasiswa berdasarkan nilai mata kuliah yang diperoleh
"""

# ============================================================================
# 1. FORMULA IPK
# ============================================================================
"""
IPK (Indeks Prestasi Kumulatif) dihitung dengan rumus:

    IPK = Σ(SKS × Nilai Angka) / Σ(SKS)

Dimana:
- SKS = Satuan Kredit Semester (bobot kredit mata kuliah)
- Nilai Angka = Konversi nilai huruf ke angka (A=4.0, B=3.0, C=2.0, D=1.0, E=0.0)
- Σ (sigma) = Penjumlahan

Contoh Perhitungan Sederhana:
┌─────────────────┬─────┬──────────────┐
│ Mata Kuliah     │ SKS │ Nilai Angka  │
├─────────────────┼─────┼──────────────┤
│ Algoritma       │  3  │     4.0 (A)  │
│ Struktur Data   │  4  │     3.0 (B)  │
│ Pemrograman     │  3  │     2.0 (C)  │
└─────────────────┴─────┴──────────────┘

Perhitungan:
- Total Bobot = (3 × 4.0) + (4 × 3.0) + (3 × 2.0)
              = 12.0 + 12.0 + 6.0
              = 30.0

- Total SKS = 3 + 4 + 3 = 10

- IPK = 30.0 / 10 = 3.0
"""

# ============================================================================
# 2. ATURAN LULUS DAN TIDAK LULUS
# ============================================================================
"""
Konversi Nilai Huruf ke Angka:
┌────────────┬──────────────┬──────────────────┐
│ Nilai Hur  │ Nilai Angka  │ Status           │
├────────────┼──────────────┼──────────────────┤
│ A          │    4.0       │ ✓ LULUS          │
│ B          │    3.0       │ ✓ LULUS          │
│ C          │    2.0       │ ✓ LULUS          │
│ D          │    1.0       │ ✓ LULUS (MIN)    │
│ E          │    0.0       │ ✗ TIDAK LULUS    │
└────────────┴──────────────┴──────────────────┘

PENTING:
- Hanya mata kuliah dengan nilai ≥ D (nilai angka ≥ 1.0) yang dihitung dalam IPK
- Mata kuliah dengan nilai E (0.0) TIDAK dihitung dalam IPK
- Jika seorang mahasiswa ambil mata kuliah dan dapat nilai E,
  mata kuliah itu diabaikan dalam perhitungan IPK
"""

# ============================================================================
# 3. PENANGANAN MATA KULIAH YANG DIULANG (RETAKE)
# ============================================================================
"""
Jika seorang mahasiswa mengulang (retake) mata kuliah:
- Hanya NILAI TERTINGGI yang digunakan dalam perhitungan IPK
- SKS hanya dihitung SATU KALI (tidak digandakan)

Contoh:
┌─────────────────────┬──────────┬─────────────────┬─────────────────┐
│ Mata Kuliah         │ Semester │ Nilai           │ Status          │
├─────────────────────┼──────────┼─────────────────┼─────────────────┤
│ Algoritma           │    1     │ C (2.0)         │ Nilai pertama   │
│ Algoritma (Retake)  │    3     │ A (4.0)         │ Nilai diambil ✓ │
└─────────────────────┴──────────┴─────────────────┴─────────────────┘

Perhitungan:
- Ambil nilai tertinggi: 4.0 (A) bukan 2.0 (C)
- Gunakan SKS hanya 3 (tidak 3+3=6)
- Bobot untuk IPK: 3 × 4.0 = 12.0

ALGORITMA:
def ambil_nilai_tertinggi(nilai_mk_list):
    nilai_per_mk = {}
    
    for mk_data in nilai_mk_list:
        nama_mk = mk_data['matakuliah']
        nilai_angka = mk_data['nilai_angka']
        
        if nama_mk not in nilai_per_mk:
            nilai_per_mk[nama_mk] = mk_data
        else:
            if nilai_angka > nilai_per_mk[nama_mk]['nilai_angka']:
                nilai_per_mk[nama_mk] = mk_data
    
    return nilai_per_mk.values()
"""

# ============================================================================
# 4. EDGE CASE: MAHASISWA SEMESTER 1 BELUM ADA NILAI
# ============================================================================
"""
Untuk mahasiswa yang baru (semester 1) yang belum mengambil mata kuliah apapun:
- Daftar nilai_mk = kosong (empty list)
- IPK = 0.0 (bukan undefined atau error)

Alasan:
- Ini adalah kondisi yang wajar untuk mahasiswa baru
- IPK 0.0 menunjukkan bahwa belum ada prestasi yang terukur
- Lebih baik daripada error atau null yang membingungkan

Implementasi:
if not mahasiswa.nilai_mk:  # List kosong
    return 0.0
"""

# ============================================================================
# 5. EDGE CASE LAINNYA: SEMUA NILAI TIDAK LULUS
# ============================================================================
"""
Jika semua nilai yang didapat adalah E (tidak lulus):
- Semua nilai E tidak dihitung (nilai < 1.0)
- Total SKS yang dihitung = 0
- Jika total_sks = 0, return 0.0 (bukan error division by zero)

Contoh:
┌────────────────┬─────┬───────────┬──────────────────┐
│ Mata Kuliah    │ SKS │ Nilai     │ Status           │
├────────────────┼─────┼───────────┼──────────────────┤
│ Algoritma      │  3  │ E (0.0)   │ Tidak dihitung   │
│ Basis Data     │  4  │ E (0.0)   │ Tidak dihitung   │
└────────────────┴─────┴───────────┴──────────────────┘

Hasil: IPK = 0.0

Implementasi:
if total_sks == 0:
    return 0.0
"""

# ============================================================================
# 6. FLOWCHART ALGORITMA
# ============================================================================
"""
START
  ↓
┌─────────────────────────────────────┐
│ Input: mahasiswa (object Mahasiswa) │
└──────────────┬──────────────────────┘
               ↓
        ┌──────────────┐
        │ Ada nilai_mk?│
        └──┬────────┬──┘
        TIDAK    YA
           ↓       ↓
       RETURN  Lanjut ke
         0.0   step berikutnya
               ↓
    ┌──────────────────────────────────┐
    │ Untuk setiap mata kuliah:        │
    │ - Ambil nilai tertinggi         │
    │   jika ada yang diulang         │
    └──────────┬───────────────────────┘
               ↓
    ┌──────────────────────────────────┐
    │ Hitung IPK:                      │
    │ - Filter nilai ≥ 1.0             │
    │ - Total bobot = SKS × Nilai      │
    │ - Total SKS dari MK yang lulus   │
    └──────────┬───────────────────────┘
               ↓
        ┌──────────────┐
        │ Total SKS>0? │
        └──┬────────┬──┘
        TIDAK    YA
           ↓      ↓
       RETURN  IPK = Total Bobot
         0.0      / Total SKS
           ↑      ↓
           └──────┘
                 ↓
            Round 2 decimal
                 ↓
              RETURN IPK
                 ↓
                END
"""

# ============================================================================
# 7. IMPLEMENTASI CODE
# ============================================================================
"""
PSEUDO CODE:

function calculate_ipk(mahasiswa):
    // Step 1: Edge case - tidak ada nilai
    if mahasiswa.nilai_mk is empty:
        return 0.0
    
    // Step 2: Ambil nilai tertinggi per mata kuliah
    nilai_terbaik = {}
    for each mk_data in mahasiswa.nilai_mk:
        nama_mk = mk_data.matakuliah
        nilai = mk_data.nilai_angka
        
        if nama_mk not in nilai_terbaik:
            nilai_terbaik[nama_mk] = mk_data
        else:
            if nilai > nilai_terbaik[nama_mk].nilai_angka:
                nilai_terbaik[nama_mk] = mk_data
    
    // Step 3: Hitung IPK (hanya MK yang lulus)
    total_bobot = 0.0
    total_sks = 0
    
    for each mk_data in nilai_terbaik.values():
        if mk_data.nilai_angka >= 1.0:  // Hanya lulus
            total_bobot += mk_data.sks * mk_data.nilai_angka
            total_sks += mk_data.sks
    
    // Step 4: Handle edge case - semua gagal
    if total_sks == 0:
        return 0.0
    
    // Step 5: Hitung dan bulatkan
    ipk = total_bobot / total_sks
    return round(ipk, 2)

end function
"""

# ============================================================================
# 8. KOMPLEKSITAS WAKTU DAN RUANG
# ============================================================================
"""
KOMPLEKSITAS WAKTU:
- O(n) dimana n = jumlah mata kuliah yang diambil mahasiswa
- Terdiri dari 2 loop:
  1. Loop pertama: ambil nilai tertinggi per MK → O(n)
  2. Loop kedua: hitung IPK → O(m) dimana m ≤ n

Total: O(n + m) = O(n)

KOMPLEKSITAS RUANG:
- O(m) untuk dictionary nilai_terbaik_per_mk
  dimana m = jumlah unique mata kuliah

KESIMPULAN:
- Efficient untuk data normal mahasiswa (10-50 mata kuliah)
- Tidak ada masalah performa bahkan untuk ribuan mahasiswa sekaligus
"""

# ============================================================================
# 9. CONTOH PENGGUNAAN LENGKAP
# ============================================================================
"""
from mahasiswa import Mahasiswa, calculate_ipk

# Create object mahasiswa
mhs = Mahasiswa("Joko Wijaya", 3)

# Add nilai
mhs.tambah_nilai("Algoritma", 3, 3.5, "A-")
mhs.tambah_nilai("Struktur Data", 4, 3.0, "B")
mhs.tambah_nilai("Basis Data", 3, 2.0, "C")

# Calculate IPK
ipk = calculate_ipk(mhs)
print(f"IPK: {ipk}")  # Output: 2.97

# IPK Calculation:
# (3×3.5 + 4×3.0 + 3×2.0) / (3+4+3)
# = (10.5 + 12 + 6) / 10
# = 28.5 / 10
# = 2.85
"""

# ============================================================================
# 10. TESTING STRATEGY
# ============================================================================
"""
Unit Test Coverage:

1. Test Input Normal
   ✓ Mahasiswa dengan semua nilai sempurna
   ✓ Mahasiswa dengan nilai bervariasi
   ✓ Mahasiswa dengan nilai minimum (D)

2. Test Retake Handling
   ✓ MK diulang dengan nilai lebih tinggi
   ✓ MK diulang dengan nilai lebih rendah
   ✓ Multiple MK diulang

3. Test Filtering (Hanya MK Lulus)
   ✓ MK dengan nilai tidak lulus (E)
   ✓ Mix lulus dan tidak lulus
   ✓ Semua MK tidak lulus

4. Test Edge Cases
   ✓ Mahasiswa tanpa nilai (semester 1)
   ✓ Single MK
   ✓ Nilai boundary (exactly 1.0)

5. Test Data Integrity
   ✓ SKS tidak tergandakan saat retake
   ✓ Nilai tertinggi selalu dipilih
   ✓ Rounding 2 desimal
"""

# ============================================================================
print(__doc__)
