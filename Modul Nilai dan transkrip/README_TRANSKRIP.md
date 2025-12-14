# Generator Transkrip Akademik PDF

## 📋 Ringkasan

Generator transkrip akademik untuk membuat dokumen transkrip mahasiswa dalam format HTML/PDF dengan styling professional yang mirip dokumen resmi universitas.

## ✨ Fitur Utama

### 1. Layout Professional
- **Header**: Logo universitas, judul 'TRANSKRIP AKADEMIK'
- **Biodata**: NIM, Nama, Program Studi, Angkatan
- **Per Semester**: Tabel dengan kolom [Kode MK | Nama MK | SKS | Nilai | Mutu]
- **Footer**: Total SKS, IPK, Predikat, TTD Dekan

### 2. Styling CSS Professional
- Typography: Times New Roman (font formal)
- Color scheme: Navy blue (#003366) untuk header dan border
- Table styling: Striped rows, hover effects
- Grade colors: A (hijau), B (biru), C/D (orange), E (merah)
- Print-optimized: Ready untuk print to PDF

### 3. Template Dinamis
- HTML template dapat diisi dengan data mahasiswa
- Support multiple semester
- Auto-calculate mutu (SKS × Nilai Angka)
- Format tanggal otomatis (Bahasa Indonesia)

## 🚀 Quick Start

### Installation

Jika ingin generate PDF langsung (optional):
```bash
pip install weasyprint
```

**Note**: WeasyPrint optional. Jika tidak terinstall, generator akan membuat file HTML yang bisa di-print to PDF dari browser.

### Usage Sederhana

```python
from transkrip_generator import TranskripData, save_html_preview, get_predikat

# 1. Buat data transkrip
transkrip = TranskripData(
    nim="2106123456",
    nama="Budi Santoso",
    program_studi="Ilmu Komputer",
    angkatan="2021"
)

# 2. Tambah data semester
semester_1 = [
    {
        'kode_mk': 'CS1001',
        'nama_mk': 'Algoritma',
        'sks': 3,
        'nilai_huruf': 'A',
        'nilai_angka': 4.0
    },
    {
        'kode_mk': 'CS1002',
        'nama_mk': 'Basis Data',
        'sks': 4,
        'nilai_huruf': 'A',
        'nilai_angka': 4.0
    }
]
transkrip.tambah_semester(1, semester_1)

# 3. Set summary
ipk = 4.0
predikat = get_predikat(ipk)
transkrip.set_summary(total_sks=7, ipk=ipk, predikat=predikat)

# 4. Generate HTML
save_html_preview(transkrip, "transkrip_budi.html")
print("✓ Transkrip generated: transkrip_budi.html")
```

### View Output

1. Buka file HTML di browser
2. Tampilan akan terlihat seperti transkrip resmi
3. Print to PDF dari browser (Ctrl+P) untuk membuat PDF

## 📖 Contoh Lengkap

Lihat file [demo_transkrip.py](demo_transkrip.py) untuk 4 contoh lengkap:

1. **Demo 1**: Transkrip sederhana dengan IPK sempurna
2. **Demo 2**: Transkrip lengkap 4 semester dengan berbagai nilai
3. **Demo 3**: Integrasi dengan fungsi `calculate_ipk()`
4. **Demo 4**: Transkrip dengan mata kuliah yang diulang

Jalankan demo:
```bash
python demo_transkrip.py
```

Output:
- `transkrip_budi_santoso.html` - IPK 4.0 (Cum Laude)
- `transkrip_siti_nurhaliza.html` - IPK 3.58, 4 semester
- `transkrip_ahmad_rizki.html` - Integrasi dengan calculate_ipk
- `transkrip_dewi_lestari.html` - Dengan MK diulang

## 🎨 Customization

### 1. Mengubah Logo

Edit fungsi `generate_logo_section()` di [transkrip_generator.py](transkrip_generator.py):

```python
def generate_logo_section() -> str:
    # Ganti dengan logo base64 atau SVG Anda
    return '''
        <div class="logo">
            <img src="data:image/png;base64,YOUR_BASE64_HERE" />
        </div>'''
```

### 2. Mengubah Color Scheme

Edit fungsi `get_css_styles()` untuk mengubah warna:

```python
# Ganti primary color (#003366) dengan warna universitas Anda
.header {
    border-bottom: 3px double #YOUR_COLOR;
}
```

### 3. Mengubah Nama Dekan

Edit fungsi `generate_transkrip_html()`:

```python
<div class="signature-name">Prof. Dr. Nama Dekan Anda</div>
<div class="signature-nip">NIP. 123456789</div>
```

## 📐 Struktur Data

### Class TranskripData

```python
TranskripData(
    nim: str,              # NIM mahasiswa
    nama: str,             # Nama lengkap
    program_studi: str,    # Nama prodi
    angkatan: str,         # Tahun angkatan
    fakultas: str,         # Nama fakultas (optional)
    universitas: str       # Nama universitas (optional)
)
```

### Format Data Semester

```python
mata_kuliah = [
    {
        'kode_mk': str,      # Kode mata kuliah (misal: "CS1001")
        'nama_mk': str,      # Nama mata kuliah lengkap
        'sks': int,          # Jumlah SKS (1-4)
        'nilai_huruf': str,  # Nilai huruf (A, B, C, D, E)
        'nilai_angka': float # Nilai angka (0.0-4.0)
    },
    # ... mata kuliah lainnya
]
```

## 🎯 Fungsi Utama

### 1. `generate_transkrip_html(data: TranskripData) -> str`

Generate HTML lengkap dari data transkrip.

**Args:**
- `data`: Object TranskripData dengan semua informasi mahasiswa

**Returns:**
- String HTML lengkap dengan CSS embedded

**Example:**
```python
html = generate_transkrip_html(transkrip)
```

### 2. `save_html_preview(data: TranskripData, output_path: str) -> bool`

Simpan transkrip sebagai file HTML.

**Args:**
- `data`: Object TranskripData
- `output_path`: Path file output (.html)

**Returns:**
- True jika berhasil, False jika gagal

**Example:**
```python
if save_html_preview(transkrip, "transkrip.html"):
    print("✓ Success!")
```

### 3. `generate_transkrip_pdf(data: TranskripData, output_path: str) -> bool`

Generate PDF langsung (requires WeasyPrint).

**Args:**
- `data`: Object TranskripData
- `output_path`: Path file output (.pdf)
- `use_weasyprint`: True untuk PDF, False untuk HTML fallback

**Returns:**
- True jika berhasil

**Example:**
```python
generate_transkrip_pdf(transkrip, "transkrip.pdf", use_weasyprint=True)
```

### 4. `get_predikat(ipk: float) -> str`

Menentukan predikat berdasarkan IPK.

**Mapping:**
- IPK ≥ 3.51: "Dengan Pujian (Cum Laude)"
- IPK 3.01-3.50: "Sangat Memuaskan"
- IPK 2.76-3.00: "Memuaskan"
- IPK 2.00-2.75: "Cukup"
- IPK < 2.00: "Kurang"

## 💡 Tips & Best Practices

### 1. Print to PDF dari Browser

Untuk hasil PDF terbaik:
1. Buka HTML di Chrome/Firefox
2. Tekan Ctrl+P atau Cmd+P
3. Pilih "Save as PDF"
4. Settings:
   - Paper size: A4
   - Margins: Default
   - Background graphics: ON (untuk warna)
   - Scale: 100%

### 2. Integrasi dengan calculate_ipk()

```python
from mahasiswa import Mahasiswa, calculate_ipk
from transkrip_generator import TranskripData, get_predikat

# Calculate IPK
mhs = Mahasiswa("Budi", 3)
mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
ipk = calculate_ipk(mhs)

# Create transkrip
transkrip = TranskripData(nim="2106", nama=mhs.nama, ...)
# ... add semester data
transkrip.set_summary(total_sks=10, ipk=ipk, predikat=get_predikat(ipk))
```

### 3. Batch Generate Multiple Transkrip

```python
mahasiswa_list = [...]  # List of mahasiswa data

for mhs_data in mahasiswa_list:
    transkrip = TranskripData(**mhs_data)
    # ... populate data
    filename = f"transkrip_{mhs_data['nim']}.html"
    save_html_preview(transkrip, filename)
    print(f"✓ Generated: {filename}")
```

## 🎨 Preview Output

### Header Section
```
┌─────────────────────────────────────────────────────────┐
│                      [LOGO UI]                          │
│           UNIVERSITAS INDONESIA                         │
│          Fakultas Ilmu Komputer                         │
│                                                         │
│            TRANSKRIP AKADEMIK                           │
└─────────────────────────────────────────────────────────┘
```

### Biodata Section
```
┌─────────────────────────────────────────────────────────┐
│ DATA MAHASISWA                                          │
├─────────────────────────────────────────────────────────┤
│ Nomor Induk Mahasiswa : 2106123456                      │
│ Nama Lengkap          : BUDI SANTOSO                    │
│ Program Studi         : Ilmu Komputer                   │
│ Angkatan              : 2021                            │
└─────────────────────────────────────────────────────────┘
```

### Semester Table
```
Semester 1 (11 SKS)
┌────────┬─────────────────────────┬─────┬───────┬──────────┐
│ Kode MK│ Nama Mata Kuliah        │ SKS │ Nilai │ Mutu     │
├────────┼─────────────────────────┼─────┼───────┼──────────┤
│ CS1001 │ Algoritma               │  3  │   A   │ 12.00    │
│ CS1002 │ Struktur Data           │  4  │   A   │ 16.00    │
│ CS1003 │ Basis Data              │  4  │   B   │ 12.00    │
└────────┴─────────────────────────┴─────┴───────┴──────────┘
```

### Summary Section
```
┌─────────────────────────────────────────────────────────┐
│             RINGKASAN AKADEMIK                          │
├─────────────────────────────────────────────────────────┤
│ Total SKS Ditempuh    : 52 SKS                          │
│ Indeks Prestasi       : 3.58                            │
│ Predikat              : Dengan Pujian (Cum Laude)       │
└─────────────────────────────────────────────────────────┘
```

## 📝 File Structure

```
transkrip_generator.py    # Main generator module
demo_transkrip.py         # Demo & examples
README_TRANSKRIP.md       # Documentation (this file)
```

## ⚙️ Technical Details

### CSS Features
- Responsive table layout
- Page break optimization untuk print
- Professional color scheme
- Typography hierarchy
- Hover effects untuk interactive view

### HTML Structure
- Semantic HTML5
- Accessible markup
- Print-friendly structure
- Embedded CSS (no external dependencies)

### Browser Compatibility
- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- IE11: Basic support (no flexbox)

## 🔍 Troubleshooting

### Issue: HTML terbuka tapi tampilan berantakan

**Solution**: Pastikan browser sudah load semua CSS. Refresh page (F5).

### Issue: Warna tidak muncul saat print

**Solution**: 
1. Print dialog → More settings
2. Enable "Background graphics"
3. Atau tambahkan di CSS:
   ```css
   @media print {
       body {
           print-color-adjust: exact;
       }
   }
   ```

### Issue: Tabel terpotong antar halaman

**Solution**: Tambahkan `page-break-inside: avoid` pada `.semester-section`

### Issue: Logo tidak muncul

**Solution**: Gunakan base64 encoded image atau SVG inline

## 📚 Resources

- [WeasyPrint Documentation](https://weasyprint.org/)
- [CSS Print Styling Guide](https://www.smashingmagazine.com/2015/01/designing-for-print-with-css/)
- [HTML to PDF Best Practices](https://developer.mozilla.org/en-US/docs/Web/CSS/@page)

## 🤝 Contributing

Untuk menambah fitur atau improve styling, edit:
1. `get_css_styles()` untuk styling
2. `generate_transkrip_html()` untuk structure
3. `TranskripData` class untuk data model

## 📄 License

Free to use for academic purposes.

---

**Status**: ✅ Production Ready  
**Last Updated**: December 14, 2025  
**Version**: 1.0
