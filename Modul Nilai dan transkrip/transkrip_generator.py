"""
Generator Transkrip Akademik PDF
Menggunakan WeasyPrint untuk generate PDF dengan styling HTML/CSS yang professional.
"""

from typing import List, Dict, Optional
from datetime import datetime
from pathlib import Path


class TranskripData:
    """Data structure untuk transkrip mahasiswa."""
    
    def __init__(
        self,
        nim: str,
        nama: str,
        program_studi: str,
        angkatan: str,
        fakultas: str = "Fakultas Ilmu Komputer",
        universitas: str = "Institut Sains Dan Teknologi Nasional"
    ):
        """Inisialisasi data transkrip."""
        self.nim = nim
        self.nama = nama
        self.program_studi = program_studi
        self.angkatan = angkatan
        self.fakultas = fakultas
        self.universitas = universitas
        self.semester_list: List[Dict] = []
        self.total_sks = 0
        self.ipk = 0.0
        self.predikat = ""
    
    def tambah_semester(self, semester: int, mata_kuliah: List[Dict[str, any]]):
        """Menambahkan data semester ke transkrip."""
        self.semester_list.append({
            'semester': semester,
            'mata_kuliah': mata_kuliah
        })
    
    def set_summary(self, total_sks: int, ipk: float, predikat: str):
        """Set ringkasan akademik."""
        self.total_sks = total_sks
        self.ipk = ipk
        self.predikat = predikat


def get_predikat(ipk: float) -> str:
    """Menentukan predikat berdasarkan IPK."""
    if ipk >= 3.51:
        return "Dengan Pujian (Cum Laude)"
    elif ipk >= 3.01:
        return "Sangat Memuaskan"
    elif ipk >= 2.76:
        return "Memuaskan"
    elif ipk >= 2.00:
        return "Cukup"
    else:
        return "Kurang"


def get_css_styles() -> str:
    """Mengembalikan CSS styles untuk transkrip."""
    return """
        <style>
        @page {
            size: A4;
            margin: 2cm 1.5cm;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Times New Roman', Times, serif;
            font-size: 11pt;
            line-height: 1.4;
            color: #000;
        }
        
        .container {
            max-width: 100%;
            margin: 0 auto;
        }
        
        /* Header Section */
        .header {
            text-align: center;
            border-bottom: 3px double #003366;
            padding-bottom: 15px;
            margin-bottom: 20px;
        }
        
        .logo {
            width: 80px;
            height: 80px;
            margin: 0 auto 10px;
        }
        
        .university-name {
            font-size: 16pt;
            font-weight: bold;
            color: #003366;
            margin-bottom: 3px;
            text-transform: uppercase;
        }
        
        .faculty-name {
            font-size: 12pt;
            color: #003366;
            margin-bottom: 15px;
        }
        
        .document-title {
            font-size: 14pt;
            font-weight: bold;
            color: #003366;
            margin-top: 15px;
            letter-spacing: 2px;
            text-transform: uppercase;
        }
        
        /* Biodata Section */
        .biodata {
            margin: 25px 0;
            border: 1px solid #003366;
            padding: 15px;
            background: #f8f9fa;
        }
        
        .biodata-title {
            font-size: 12pt;
            font-weight: bold;
            color: #003366;
            margin-bottom: 10px;
            border-bottom: 2px solid #003366;
            padding-bottom: 5px;
        }
        
        .biodata-table {
            width: 100%;
        }
        
        .biodata-table td {
            padding: 5px 0;
        }
        
        .biodata-table td:first-child {
            width: 150px;
            font-weight: bold;
        }
        
        .biodata-table td:nth-child(2) {
            width: 20px;
        }
        
        /* Semester Section */
        .semester-section {
            margin: 25px 0;
            page-break-inside: avoid;
        }
        
        .semester-title {
            font-size: 11pt;
            font-weight: bold;
            color: #003366;
            background: #e6f0ff;
            padding: 8px 10px;
            margin-bottom: 10px;
            border-left: 4px solid #003366;
        }
        
        /* Table Styles */
        .mk-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 15px;
        }
        
        .mk-table thead {
            background: #003366;
            color: white;
        }
        
        .mk-table th {
            padding: 10px 8px;
            text-align: left;
            font-weight: bold;
            font-size: 10pt;
            border: 1px solid #003366;
        }
        
        .mk-table td {
            padding: 8px;
            border: 1px solid #ccc;
            font-size: 10pt;
        }
        
        .mk-table tbody tr:nth-child(even) {
            background: #f8f9fa;
        }
        
        .mk-table tbody tr:hover {
            background: #e6f0ff;
        }
        
        /* Column widths */
        .col-kode { width: 12%; text-align: center; }
        .col-nama { width: 48%; }
        .col-sks { width: 10%; text-align: center; }
        .col-nilai { width: 10%; text-align: center; font-weight: bold; }
        .col-mutu { width: 20%; text-align: center; }
        
        /* Summary Section */
        .summary {
            margin-top: 30px;
            border: 2px solid #003366;
            padding: 20px;
            background: #f8f9fa;
            page-break-inside: avoid;
        }
        
        .summary-title {
            font-size: 12pt;
            font-weight: bold;
            color: #003366;
            margin-bottom: 15px;
            text-align: center;
            text-transform: uppercase;
        }
        
        .summary-table {
            width: 100%;
            border-collapse: collapse;
        }
        
        .summary-table td {
            padding: 10px;
            border-bottom: 1px solid #ddd;
        }
        
        .summary-table td:first-child {
            width: 200px;
            font-weight: bold;
        }
        
        .summary-table td:nth-child(2) {
            width: 20px;
        }
        
        .ipk-value {
            font-size: 18pt;
            font-weight: bold;
            color: #003366;
        }
        
        .predikat-value {
            font-size: 12pt;
            font-weight: bold;
            color: #006600;
        }
        
        /* Signature Section */
        .signature {
            margin-top: 40px;
            text-align: right;
            page-break-inside: avoid;
        }
        
        .signature-content {
            display: inline-block;
            text-align: center;
            min-width: 250px;
        }
        
        .signature-location {
            margin-bottom: 5px;
        }
        
        .signature-title {
            font-weight: bold;
            margin-bottom: 80px;
        }
        
        .signature-name {
            font-weight: bold;
            border-top: 1px solid #000;
            padding-top: 5px;
            display: inline-block;
            min-width: 200px;
        }
        
        .signature-nip {
            font-size: 10pt;
            margin-top: 3px;
        }
        
        /* Footer */
        .footer-note {
            margin-top: 30px;
            font-size: 9pt;
            color: #666;
            border-top: 1px solid #ccc;
            padding-top: 10px;
        }
        
        /* Grade Colors */
        .grade-a { color: #006600; font-weight: bold; }
        .grade-b { color: #0066cc; font-weight: bold; }
        .grade-c { color: #cc6600; font-weight: bold; }
        .grade-d { color: #cc6600; }
        .grade-e { color: #cc0000; font-weight: bold; }
        
        @media print {
            body {
                print-color-adjust: exact;
                -webkit-print-color-adjust: exact;
            }
        }
        </style>
    """


def generate_logo_section() -> str:
    """Generate section logo untuk header."""
    return '''
            <div class="logo" style="border: 2px solid #003366; border-radius: 50%; 
                 display: flex; align-items: center; justify-content: center;
                 background: linear-gradient(135deg, #003366 0%, #0066cc 100%);
                 color: white; font-weight: bold; font-size: 24pt;">
                UI
            </div>'''


def generate_semester_html(semester_data: Dict) -> str:
    """Generate HTML untuk satu semester."""
    semester = semester_data['semester']
    mata_kuliah_list = semester_data['mata_kuliah']
    
    rows_html = ""
    total_sks_semester = 0
    
    for mk in mata_kuliah_list:
        nilai_huruf = mk['nilai_huruf']
        grade_class = f"grade-{nilai_huruf.lower()}"
        mutu = mk['sks'] * mk['nilai_angka']
        total_sks_semester += mk['sks']
        
        rows_html += f'''
                <tr>
                    <td class="col-kode">{mk['kode_mk']}</td>
                    <td class="col-nama">{mk['nama_mk']}</td>
                    <td class="col-sks">{mk['sks']}</td>
                    <td class="col-nilai {grade_class}">{nilai_huruf}</td>
                    <td class="col-mutu">{mutu:.2f}</td>
                </tr>'''
    
    semester_html = f'''
        <div class="semester-section">
            <div class="semester-title">Semester {semester} ({total_sks_semester} SKS)</div>
            <table class="mk-table">
                <thead>
                    <tr>
                        <th class="col-kode">Kode MK</th>
                        <th class="col-nama">Nama Mata Kuliah</th>
                        <th class="col-sks">SKS</th>
                        <th class="col-nilai">Nilai</th>
                        <th class="col-mutu">Mutu (SKS×Nilai)</th>
                    </tr>
                </thead>
                <tbody>
                    {rows_html}
                </tbody>
            </table>
        </div>'''
    
    return semester_html


def generate_transkrip_html(data: TranskripData) -> str:
    """Generate HTML lengkap untuk transkrip."""
    
    # Generate semester sections
    semester_sections_html = ""
    for semester_data in data.semester_list:
        semester_sections_html += generate_semester_html(semester_data)
    
    # Format tanggal
    now = datetime.now()
    tanggal_cetak = now.strftime("%d %B %Y")
    waktu_cetak = now.strftime("%d %B %Y pukul %H:%M WIB")
    
    # Build complete HTML
    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Transkrip Akademik - {data.nama}</title>
    {get_css_styles()}
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            {generate_logo_section()}
            <div class="university-name">{data.universitas}</div>
            <div class="faculty-name">{data.fakultas}</div>
            <div class="document-title">Transkrip Akademik</div>
        </div>
        
        <!-- Biodata -->
        <div class="biodata">
            <div class="biodata-title">DATA MAHASISWA</div>
            <table class="biodata-table">
                <tr>
                    <td>Nomor Induk Mahasiswa</td>
                    <td>:</td>
                    <td>{data.nim}</td>
                </tr>
                <tr>
                    <td>Nama Lengkap</td>
                    <td>:</td>
                    <td><strong>{data.nama}</strong></td>
                </tr>
                <tr>
                    <td>Program Studi</td>
                    <td>:</td>
                    <td>{data.program_studi}</td>
                </tr>
                <tr>
                    <td>Angkatan</td>
                    <td>:</td>
                    <td>{data.angkatan}</td>
                </tr>
            </table>
        </div>
        
        <!-- Semester Data -->
        {semester_sections_html}
        
        <!-- Summary -->
        <div class="summary">
            <div class="summary-title">Ringkasan Akademik</div>
            <table class="summary-table">
                <tr>
                    <td>Total SKS Ditempuh</td>
                    <td>:</td>
                    <td><strong>{data.total_sks} SKS</strong></td>
                </tr>
                <tr>
                    <td>Indeks Prestasi Kumulatif</td>
                    <td>:</td>
                    <td><span class="ipk-value">{data.ipk:.2f}</span></td>
                </tr>
                <tr>
                    <td>Predikat</td>
                    <td>:</td>
                    <td><span class="predikat-value">{data.predikat}</span></td>
                </tr>
            </table>
        </div>
        
        <!-- Signature -->
        <div class="signature">
            <div class="signature-content">
                <div class="signature-location">Jakarta, {tanggal_cetak}</div>
                <div class="signature-title">Dekan {data.fakultas}</div>
                <div class="signature-name">Prof. Dr. Ir. Muhammad Anis, M.Comp.Sc.</div>
                <div class="signature-nip">NIP. 196108091986011001</div>
            </div>
        </div>
        
        <!-- Footer Note -->
        <div class="footer-note">
            <p><em>Dokumen ini dicetak secara elektronik dan sah tanpa tanda tangan basah.</em></p>
            <p>Dicetak pada: {waktu_cetak}</p>
        </div>
    </div>
</body>
</html>'''
    
    return html


def generate_transkrip_pdf(
    data: TranskripData,
    output_path: str,
    use_weasyprint: bool = True
) -> bool:
    """Generate PDF transkrip akademik."""
    try:
        html_content = generate_transkrip_html(data)
        
        if use_weasyprint:
            try:
                from weasyprint import HTML
                HTML(string=html_content).write_pdf(output_path)
                return True
            except ImportError:
                print("ERROR: WeasyPrint tidak terinstall.")
                print("Install dengan: pip install weasyprint")
                return False
        else:
            # Fallback: Save as HTML
            output_html = output_path.replace('.pdf', '.html')
            with open(output_html, 'w', encoding='utf-8') as f:
                f.write(html_content)
            print(f"WeasyPrint tidak tersedia. HTML disimpan di: {output_html}")
            print("Buka file HTML tersebut dan print to PDF dari browser.")
            return True
            
    except Exception as e:
        print(f"ERROR: Gagal generate PDF - {e}")
        return False


def save_html_preview(data: TranskripData, output_path: str) -> bool:
    """Simpan HTML preview."""
    try:
        html_content = generate_transkrip_html(data)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return True
    except Exception as e:
        print(f"ERROR: Gagal save HTML - {e}")
        return False
