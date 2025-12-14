"""
Modul untuk menghitung IPK mahasiswa berdasarkan nilai yang diperoleh.
"""

from typing import List, Dict, Union


class Mahasiswa:
    """Class untuk merepresentasikan data mahasiswa."""
    
    def __init__(self, nama: str, semester: int):
        """
        Inisialisasi data mahasiswa.
        
        Args:
            nama: Nama mahasiswa
            semester: Semester saat ini (1-8)
        """
        self.nama = nama
        self.semester = semester
        self.nilai_mk = []  # List of {matakuliah, sks, nilai_angka, nilai_huruf}
    
    def tambah_nilai(self, matakuliah: str, sks: int, nilai_angka: float, nilai_huruf: str, semester: int = None):
        """
        Menambahkan nilai mata kuliah untuk mahasiswa.
        
        Args:
            matakuliah: Nama mata kuliah
            sks: Jumlah SKS
            nilai_angka: Nilai dalam bentuk angka (0.0-4.0)
            nilai_huruf: Nilai dalam bentuk huruf (A, B, C, D, E)
            semester: Semester mata kuliah diambil (optional, untuk calculate_ips)
        """
        self.nilai_mk.append({
            'matakuliah': matakuliah,
            'sks': sks,
            'nilai_angka': nilai_angka,
            'nilai_huruf': nilai_huruf,
            'semester': semester
        })


def nilai_huruf_to_angka(nilai_huruf: str) -> float:
    """
    Konversi nilai huruf ke nilai angka.
    
    Args:
        nilai_huruf: Nilai dalam bentuk huruf (A, B, C, D, E)
    
    Returns:
        Nilai dalam bentuk angka (0.0-4.0)
    
    Raises:
        ValueError: Jika nilai huruf tidak valid
    """
    konversi = {
        'A': 4.0,
        'B': 3.0,
        'C': 2.0,
        'D': 1.0,
        'E': 0.0
    }
    
    nilai_huruf = nilai_huruf.upper()
    if nilai_huruf not in konversi:
        raise ValueError(f"Nilai huruf '{nilai_huruf}' tidak valid")
    
    return konversi[nilai_huruf]


def calculate_ipk(mahasiswa: Mahasiswa) -> float:
    """
    Menghitung IPK (Indeks Prestasi Kumulatif) mahasiswa.
    
    Aturan:
    - IPK = Σ(SKS × Nilai Angka) / Σ(SKS)
    - Hanya hitung MK yang sudah lulus (nilai ≥ D, yaitu nilai_angka >= 1.0)
    - Jika MK diulang, ambil nilai tertinggi
    - Jika mahasiswa belum ada nilai (semester 1 tanpa nilai), return 0.0
    
    Args:
        mahasiswa: Object Mahasiswa yang akan dihitung IPK-nya
    
    Returns:
        Nilai IPK dalam format float (0.0-4.0)
    """
    
    # Edge case: mahasiswa belum ada nilai
    if not mahasiswa.nilai_mk:
        return 0.0
    
    # Dictionary untuk menyimpan nilai tertinggi per mata kuliah
    nilai_terbaik_per_mk = {}
    
    for mk_data in mahasiswa.nilai_mk:
        matakuliah = mk_data['matakuliah']
        nilai_angka = mk_data['nilai_angka']
        
        # Simpan nilai tertinggi jika mata kuliah pernah diambil sebelumnya
        if matakuliah not in nilai_terbaik_per_mk:
            nilai_terbaik_per_mk[matakuliah] = mk_data
        else:
            # Ambil nilai tertinggi
            if nilai_angka > nilai_terbaik_per_mk[matakuliah]['nilai_angka']:
                nilai_terbaik_per_mk[matakuliah] = mk_data
    
    # Hitung IPK hanya dari MK yang lulus (nilai >= D = 1.0)
    total_bobot = 0.0
    total_sks = 0
    
    for mk_data in nilai_terbaik_per_mk.values():
        nilai_angka = mk_data['nilai_angka']
        sks = mk_data['sks']
        
        # Hanya hitung jika lulus (nilai >= 1.0)
        if nilai_angka >= 1.0:
            total_bobot += sks * nilai_angka
            total_sks += sks
    
    # Handle edge case: tidak ada MK yang lulus
    if total_sks == 0:
        return 0.0
    
    ipk = total_bobot / total_sks
    
    # Round ke 2 desimal
    return round(ipk, 2)


def calculate_ips(mahasiswa: Mahasiswa, semester: int) -> float:
    """
    Menghitung IPS (Indeks Prestasi Semester) untuk semester tertentu.
    
    Aturan:
    - IPS = Σ(SKS × Nilai Angka) / Σ(SKS) untuk semester tertentu
    - Hanya hitung MK yang sudah lulus (nilai ≥ D, yaitu nilai_angka >= 1.0)
    - Jika MK diulang dalam semester yang sama, ambil nilai tertinggi
    - Jika semester belum ada nilai atau tidak valid, return 0.0
    
    Args:
        mahasiswa: Object Mahasiswa yang akan dihitung IPS-nya
        semester: Nomor semester yang akan dihitung (1-8)
    
    Returns:
        Nilai IPS dalam format float (0.0-4.0)
    
    Example:
        >>> mhs = Mahasiswa("Budi", 3)
        >>> mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=1)
        >>> mhs.tambah_nilai("Database", 3, 3.0, "B", semester=1)
        >>> calculate_ips(mhs, 1)  # Output: 3.5
    """
    
    # Validasi semester
    if semester < 1 or semester > 8:
        return 0.0
    
    # Filter nilai hanya untuk semester yang diminta
    nilai_semester = [
        mk for mk in mahasiswa.nilai_mk 
        if mk.get('semester') == semester
    ]
    
    # Edge case: semester belum ada nilai
    if not nilai_semester:
        return 0.0
    
    # Dictionary untuk menyimpan nilai tertinggi per mata kuliah dalam semester ini
    nilai_terbaik_per_mk = {}
    
    for mk_data in nilai_semester:
        matakuliah = mk_data['matakuliah']
        nilai_angka = mk_data['nilai_angka']
        
        # Simpan nilai tertinggi jika mata kuliah pernah diambil sebelumnya dalam semester yang sama
        if matakuliah not in nilai_terbaik_per_mk:
            nilai_terbaik_per_mk[matakuliah] = mk_data
        else:
            # Ambil nilai tertinggi
            if nilai_angka > nilai_terbaik_per_mk[matakuliah]['nilai_angka']:
                nilai_terbaik_per_mk[matakuliah] = mk_data
    
    # Hitung IPS hanya dari MK yang lulus (nilai >= D = 1.0)
    total_bobot = 0.0
    total_sks = 0
    
    for mk_data in nilai_terbaik_per_mk.values():
        nilai_angka = mk_data['nilai_angka']
        sks = mk_data['sks']
        
        # Hanya hitung jika lulus (nilai >= 1.0)
        if nilai_angka >= 1.0:
            total_bobot += sks * nilai_angka
            total_sks += sks
    
    # Handle edge case: tidak ada MK yang lulus dalam semester ini
    if total_sks == 0:
        return 0.0
    
    ips = total_bobot / total_sks
    
    # Round ke 2 desimal
    return round(ips, 2)
