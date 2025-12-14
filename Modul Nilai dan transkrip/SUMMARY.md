## RINGKASAN IMPLEMENTASI FUNGSI calculate_ipk

### 📋 Deliverables

Implementasi lengkap fungsi `calculate_ipk` dengan 3 file utama:

#### 1. **mahasiswa.py** - File Implementasi Utama
- **Class Mahasiswa**: Merepresentasikan data mahasiswa
  - `__init__(nama, semester)`: Inisialisasi mahasiswa
  - `tambah_nilai(matakuliah, sks, nilai_angka, nilai_huruf)`: Menambah nilai MK

- **Fungsi calculate_ipk(mahasiswa)**: Menghitung IPK dengan aturan:
  - ✅ Formula: IPK = Σ(SKS × Nilai Angka) / Σ(SKS)
  - ✅ Hanya hitung MK lulus (nilai ≥ D = 1.0)
  - ✅ Jika MK diulang, ambil nilai tertinggi
  - ✅ Handle edge case: mahasiswa semester 1 → return 0.0

- **Fungsi nilai_huruf_to_angka(nilai_huruf)**: Konversi nilai huruf ke angka

#### 2. **test_mahasiswa.py** - Unit Test Lengkap
**Total: 18 Unit Test** dengan Coverage:

**3 Test Utama (Sesuai Requirement):**
```
✅ test_ipk_sempurna_semua_a
   Mahasiswa: Algoritma (3 SKS, A), Struktur Data (4 SKS, A), Pemrograman (3 SKS, A)
   Expected IPK: 4.0
   
✅ test_ipk_dengan_mk_diulang
   Mahasiswa: Algoritma (2.0→4.0), Struktur Data (3.0)
   Expected IPK: 3.43
   Note: Ambil nilai tertinggi Algoritma (4.0)
   
✅ test_ipk_semester_awal_belum_ada_nilai
   Mahasiswa: Baru semester 1, tanpa nilai apapun
   Expected IPK: 0.0
   Note: Edge case untuk mahasiswa tanpa nilai
```

**Test Tambahan:**
- 7 test konversi nilai huruf (A-E, lowercase, invalid)
- 6 test perhitungan IPK dengan berbagai skenario
- 3 test edge case tambahan (single MK, semua gagal, multiple retake)

**Hasil Testing:**
```
Ran 18 tests in 0.012s
OK ✓
```

#### 3. **demo_ipk.py** - Demonstrasi Penggunaan
5 demo scenario dengan output lengkap:
1. IPK Sempurna (Semua A) → 4.0
2. MK Diulang (nilai terbaik dipilih) → 3.0
3. Semester Awal (belum ada nilai) → 0.0
4. Nilai Tidak Lulus (E diabaikan) → 3.5
5. Kompleks Mix (MK diulang + ada E + berbagai nilai) → 2.42

---

### 🎯 Aturan Implementasi

#### Konversi Nilai Huruf → Angka
| Huruf | Angka | Status |
|-------|-------|--------|
| A | 4.0 | ✓ Lulus |
| B | 3.0 | ✓ Lulus |
| C | 2.0 | ✓ Lulus |
| D | 1.0 | ✓ Lulus |
| E | 0.0 | ✗ Tidak |

#### Ketentuan Perhitungan
1. **Hanya MK Lulus**: nilai angka ≥ 1.0 (minimum D)
   - MK dengan nilai E (0.0) tidak dihitung
   - MK dengan nilai < 1.0 tidak masuk IPK

2. **Jika MK Diulang**: Ambil nilai tertinggi
   - Algoritma nilai pertama: 2.0 (C)
   - Algoritma nilai ulang: 4.0 (A) ← **Ambil ini**
   - SKS tetap 3 (tidak dihitung 2×)

3. **Edge Case - Belum Ada Nilai**: Return 0.0
   - Mahasiswa baru semester 1
   - List nilai kosong → IPK = 0.0

---

### 📊 Contoh Perhitungan Detail

**Scenario: Mahasiswa dengan MK Diulang**

```
Input Data:
├── Algoritma: 3 SKS, Nilai 2.0 (pertama kali)
├── Algoritma: 3 SKS, Nilai 4.0 (retake) ← Ambil nilai ini
├── Struktur Data: 4 SKS, Nilai 3.0
└── Pemrograman: 3 SKS, Nilai 2.5

Proses:
1. Ambil nilai tertinggi per MK:
   - Algoritma: 4.0 (bukan 2.0)
   - Struktur Data: 3.0
   - Pemrograman: 2.5

2. Filter hanya MK lulus (nilai ≥ 1.0):
   - Semua lulus ✓

3. Hitung IPK:
   - Total Bobot = (3×4.0) + (4×3.0) + (3×2.5)
                 = 12.0 + 12.0 + 7.5 = 31.5
   - Total SKS = 3 + 4 + 3 = 10
   - IPK = 31.5 / 10 = 3.15

Output: IPK = 3.15
```

---

### 🗂️ Struktur File

```
Modul Nilai dan transkrip/
├── mahasiswa.py              # Implementasi utama
├── test_mahasiswa.py         # 18 unit test
├── demo_ipk.py               # 5 demo scenario
├── README.md                 # Dokumentasi user
├── DOKUMENTASI_TEKNIS.md     # Dokumentasi teknis
└── SUMMARY.md                # File ini
```

---

### ✅ Checklist Requirement

- [x] Implementasi fungsi `calculate_ipk`
- [x] Formula IPK: Σ(SKS × Nilai Angka) / Σ(SKS)
- [x] Hanya hitung MK lulus (nilai ≥ D)
- [x] MK diulang: ambil nilai tertinggi
- [x] Edge case: mahasiswa semester 1 → return 0.0
- [x] Unit test: mahasiswa nilai sempurna (semua A)
- [x] Unit test: mahasiswa dengan MK diulang
- [x] Unit test: mahasiswa semester awal (belum ada nilai)
- [x] Dokumentasi lengkap dengan contoh
- [x] Demo penggunaan dengan output

---

### 🚀 Cara Menggunakan

**Menjalankan Unit Test:**
```bash
python test_mahasiswa.py
```

**Menjalankan Demo:**
```bash
python demo_ipk.py
```

**Contoh Kode:**
```python
from mahasiswa import Mahasiswa, calculate_ipk

# Buat object mahasiswa
mhs = Mahasiswa("Budi Santoso", 3)

# Tambah nilai
mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
mhs.tambah_nilai("Struktur Data", 4, 4.0, "A")
mhs.tambah_nilai("Pemrograman", 3, 4.0, "A")

# Hitung IPK
ipk = calculate_ipk(mhs)
print(f"IPK: {ipk}")  # Output: 4.0
```

---

### 📈 Test Coverage

| Kategori | Jumlah | Status |
|----------|--------|--------|
| Class Tests | 2 | ✓ |
| Konversi Nilai | 7 | ✓ |
| Perhitungan IPK | 6 | ✓ |
| Edge Cases | 3 | ✓ |
| **Total** | **18** | **✓ OK** |

---

### 💡 Fitur Spesial

1. **Rounding 2 Desimal**: IPK dibulatkan otomatis ke 2 desimal
2. **Error Handling**: Konversi nilai invalid raise ValueError
3. **Type Hints**: Semua function memiliki type annotation
4. **Docstring Lengkap**: Dokumentasi di setiap function
5. **Edge Case Safe**: Handle semua kemungkinan edge case

---

### 📝 Catatan Implementasi

- **Kompleksitas Waktu**: O(n) dimana n = jumlah MK
- **Kompleksitas Ruang**: O(m) dimana m = unique MK
- **Khusus**: Menggunakan dictionary untuk efficient lookup nilai tertinggi
- **Robustness**: Handle semua edge case tanpa error

---

Generated: December 14, 2025
Status: ✅ COMPLETE & TESTED
