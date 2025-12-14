"""
Unit test untuk fungsi calculate_ipk dan class Mahasiswa.
"""

import unittest
from mahasiswa import Mahasiswa, calculate_ipk, nilai_huruf_to_angka


class TestMahasiswa(unittest.TestCase):
    """Test case untuk class Mahasiswa."""
    
    def test_init_mahasiswa(self):
        """Test inisialisasi mahasiswa."""
        mhs = Mahasiswa("Budi Santoso", 1)
        self.assertEqual(mhs.nama, "Budi Santoso")
        self.assertEqual(mhs.semester, 1)
        self.assertEqual(len(mhs.nilai_mk), 0)
    
    def test_tambah_nilai(self):
        """Test menambahkan nilai ke mahasiswa."""
        mhs = Mahasiswa("Ani Wijaya", 2)
        mhs.tambah_nilai("Algoritma", 3, 3.5, "A")
        
        self.assertEqual(len(mhs.nilai_mk), 1)
        self.assertEqual(mhs.nilai_mk[0]['matakuliah'], "Algoritma")
        self.assertEqual(mhs.nilai_mk[0]['sks'], 3)
        self.assertEqual(mhs.nilai_mk[0]['nilai_angka'], 3.5)


class TestNilaiHurofToAngka(unittest.TestCase):
    """Test case untuk fungsi konversi nilai huruf ke angka."""
    
    def test_konversi_a(self):
        """Test konversi nilai A."""
        self.assertEqual(nilai_huruf_to_angka('A'), 4.0)
    
    def test_konversi_b(self):
        """Test konversi nilai B."""
        self.assertEqual(nilai_huruf_to_angka('B'), 3.0)
    
    def test_konversi_c(self):
        """Test konversi nilai C."""
        self.assertEqual(nilai_huruf_to_angka('C'), 2.0)
    
    def test_konversi_d(self):
        """Test konversi nilai D."""
        self.assertEqual(nilai_huruf_to_angka('D'), 1.0)
    
    def test_konversi_e(self):
        """Test konversi nilai E."""
        self.assertEqual(nilai_huruf_to_angka('E'), 0.0)
    
    def test_konversi_lowercase(self):
        """Test konversi dengan huruf kecil."""
        self.assertEqual(nilai_huruf_to_angka('a'), 4.0)
    
    def test_konversi_invalid(self):
        """Test konversi dengan nilai tidak valid."""
        with self.assertRaises(ValueError):
            nilai_huruf_to_angka('F')


class TestCalculateIPK(unittest.TestCase):
    """Test case untuk fungsi calculate_ipk."""
    
    def test_ipk_sempurna_semua_a(self):
        """
        Test case: Mahasiswa dengan nilai sempurna (semua A).
        
        Scenario:
        - Algoritma: 3 SKS, nilai A (4.0)
        - Struktur Data: 4 SKS, nilai A (4.0)
        - Pemrograman: 3 SKS, nilai A (4.0)
        
        Expected: IPK = (3×4.0 + 4×4.0 + 3×4.0) / (3+4+3) = 40/10 = 4.0
        """
        mhs = Mahasiswa("Budi Sempurna", 2)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
        mhs.tambah_nilai("Struktur Data", 4, 4.0, "A")
        mhs.tambah_nilai("Pemrograman", 3, 4.0, "A")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 4.0)
    
    def test_ipk_dengan_mk_diulang(self):
        """
        Test case: Mahasiswa dengan MK yang diulang.
        
        Scenario:
        - Algoritma (pertama): 3 SKS, nilai C (2.0)
        - Algoritma (diulang): 3 SKS, nilai A (4.0)  ← Ambil nilai ini (tertinggi)
        - Struktur Data: 4 SKS, nilai B (3.0)
        
        Expected: IPK = (3×4.0 + 4×3.0) / (3+4) = 24/7 ≈ 3.43
        """
        mhs = Mahasiswa("Ani Perbaikan", 4)
        mhs.tambah_nilai("Algoritma", 3, 2.0, "C")
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A")  # Nilai diulang
        mhs.tambah_nilai("Struktur Data", 4, 3.0, "B")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 3.43)
    
    def test_ipk_semester_awal_belum_ada_nilai(self):
        """
        Test case: Mahasiswa semester 1 belum ada nilai.
        
        Scenario:
        - Mahasiswa baru semester 1 belum punya nilai apapun
        
        Expected: IPK = 0.0
        """
        mhs = Mahasiswa("Citra Baru", 1)
        # Tidak ada nilai yang ditambahkan
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 0.0)
    
    def test_ipk_dengan_nilai_tidak_lulus(self):
        """
        Test case: Mahasiswa dengan beberapa nilai tidak lulus.
        
        Scenario:
        - Algoritma: 3 SKS, nilai A (4.0) → Lulus
        - Basis Data: 4 SKS, nilai E (0.0) → Tidak lulus
        - Pemrograman: 3 SKS, nilai B (3.0) → Lulus
        
        Expected: IPK = (3×4.0 + 3×3.0) / (3+3) = 21/6 = 3.5
        (Nilai E tidak dihitung karena tidak lulus)
        """
        mhs = Mahasiswa("Doni Sebagian", 3)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
        mhs.tambah_nilai("Basis Data", 4, 0.0, "E")
        mhs.tambah_nilai("Pemrograman", 3, 3.0, "B")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 3.5)
    
    def test_ipk_dengan_nilai_d_dihitung(self):
        """
        Test case: Mahasiswa dengan nilai D tetap dihitung (lulus minimum).
        
        Scenario:
        - Algoritma: 3 SKS, nilai D (1.0)
        - Struktur Data: 3 SKS, nilai D (1.0)
        
        Expected: IPK = (3×1.0 + 3×1.0) / (3+3) = 6/6 = 1.0
        """
        mhs = Mahasiswa("Eka Minimal", 2)
        mhs.tambah_nilai("Algoritma", 3, 1.0, "D")
        mhs.tambah_nilai("Struktur Data", 3, 1.0, "D")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 1.0)
    
    def test_ipk_kompleks_mix_nilai(self):
        """
        Test case: Perhitungan IPK yang kompleks dengan berbagai nilai.
        
        Scenario:
        - Algoritma: 3 SKS, nilai B (3.0)
        - Algoritma (diulang): 3 SKS, nilai A (4.0) → Ambil ini
        - Struktur Data: 4 SKS, nilai C (2.0)
        - Basis Data: 3 SKS, nilai E (0.0) → Tidak dihitung
        - Pemrograman: 2 SKS, nilai B (3.0)
        
        Expected: IPK = (3×4.0 + 4×2.0 + 2×3.0) / (3+4+2) 
                       = (12 + 8 + 6) / 9 
                       = 26/9 ≈ 2.89
        """
        mhs = Mahasiswa("Farah Kompleks", 5)
        mhs.tambah_nilai("Algoritma", 3, 3.0, "B")
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A")
        mhs.tambah_nilai("Struktur Data", 4, 2.0, "C")
        mhs.tambah_nilai("Basis Data", 3, 0.0, "E")
        mhs.tambah_nilai("Pemrograman", 2, 3.0, "B")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 2.89)


class TestEdgeCases(unittest.TestCase):
    """Test case untuk edge cases."""
    
    def test_single_mk_a(self):
        """Test dengan hanya satu mata kuliah bernilai A."""
        mhs = Mahasiswa("Gita Single", 1)
        mhs.tambah_nilai("Matematika", 4, 4.0, "A")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 4.0)
    
    def test_all_mk_not_passed(self):
        """Test dengan semua mata kuliah tidak lulus."""
        mhs = Mahasiswa("Hendra Gagal", 2)
        mhs.tambah_nilai("Algoritma", 3, 0.0, "E")
        mhs.tambah_nilai("Basis Data", 4, 0.0, "E")
        
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 0.0)
    
    def test_multiple_mk_diulang(self):
        """Test dengan multiple mata kuliah yang diulang."""
        mhs = Mahasiswa("Ira Multi Ulang", 6)
        # Algoritma diulang
        mhs.tambah_nilai("Algoritma", 3, 2.0, "C")
        mhs.tambah_nilai("Algoritma", 3, 3.5, "B+")  # Ambil ini (tertinggi)
        
        # Basis Data diulang
        mhs.tambah_nilai("Basis Data", 4, 1.0, "D")
        mhs.tambah_nilai("Basis Data", 4, 3.0, "B")  # Ambil ini (tertinggi)
        
        # Expected: IPK = (3×3.5 + 4×3.0) / (3+4) = (10.5 + 12) / 7 = 22.5/7 ≈ 3.21
        ipk = calculate_ipk(mhs)
        self.assertEqual(ipk, 3.21)


def run_tests():
    """Menjalankan semua unit tests."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test cases
    suite.addTests(loader.loadTestsFromTestCase(TestMahasiswa))
    suite.addTests(loader.loadTestsFromTestCase(TestNilaiHurofToAngka))
    suite.addTests(loader.loadTestsFromTestCase(TestCalculateIPK))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == '__main__':
    run_tests()
