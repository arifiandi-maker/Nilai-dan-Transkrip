"""
Unit Tests untuk Missing Features
===================================
1. calculate_ips() - IP per semester
2. Presensi validation (<75% blocking)
"""

import pytest
from mahasiswa import Mahasiswa, calculate_ipk, calculate_ips
from grade_audit_manager import GradeAuditManager
import os


class TestCalculateIPS:
    """Test cases untuk calculate_ips() function."""
    
    def test_ips_semester_1(self):
        """Test IPS semester 1 dengan 2 mata kuliah."""
        mhs = Mahasiswa("Budi", 1)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=1)
        mhs.tambah_nilai("Database", 3, 3.0, "B", semester=1)
        
        ips = calculate_ips(mhs, 1)
        
        # IPS = (3*4.0 + 3*3.0) / (3+3) = 21/6 = 3.5
        assert ips == 3.5
    
    def test_ips_semester_berbeda(self):
        """Test IPS hanya menghitung semester yang diminta."""
        mhs = Mahasiswa("Ani", 2)
        # Semester 1
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=1)
        mhs.tambah_nilai("Database", 3, 3.0, "B", semester=1)
        # Semester 2
        mhs.tambah_nilai("Web", 3, 2.0, "C", semester=2)
        mhs.tambah_nilai("Mobile", 3, 3.0, "B", semester=2)
        
        ips_sem1 = calculate_ips(mhs, 1)
        ips_sem2 = calculate_ips(mhs, 2)
        
        # Semester 1: (3*4.0 + 3*3.0) / 6 = 3.5
        assert ips_sem1 == 3.5
        # Semester 2: (3*2.0 + 3*3.0) / 6 = 2.5
        assert ips_sem2 == 2.5
    
    def test_ips_dengan_nilai_e(self):
        """Test IPS dengan nilai E tidak dihitung."""
        mhs = Mahasiswa("Charlie", 3)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=3)
        mhs.tambah_nilai("Database", 3, 0.0, "E", semester=3)  # Gagal
        
        ips = calculate_ips(mhs, 3)
        
        # Hanya Algoritma dihitung (E tidak masuk)
        # IPS = (3*4.0) / 3 = 4.0
        assert ips == 4.0
    
    def test_ips_semester_kosong(self):
        """Test IPS semester yang tidak ada nilai."""
        mhs = Mahasiswa("Diana", 2)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=1)
        
        ips = calculate_ips(mhs, 2)  # Semester 2 kosong
        
        assert ips == 0.0
    
    def test_ips_semester_invalid(self):
        """Test IPS dengan semester invalid (<1 atau >8)."""
        mhs = Mahasiswa("Eva", 1)
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=1)
        
        ips_negative = calculate_ips(mhs, 0)
        ips_terlalu_besar = calculate_ips(mhs, 9)
        
        assert ips_negative == 0.0
        assert ips_terlalu_besar == 0.0
    
    def test_ips_mata_kuliah_diulang_dalam_semester(self):
        """Test IPS dengan MK diulang dalam semester yang sama (ambil tertinggi)."""
        mhs = Mahasiswa("Frank", 4)
        mhs.tambah_nilai("Algoritma", 3, 2.0, "C", semester=4)  # Pertama kali
        mhs.tambah_nilai("Algoritma", 3, 4.0, "A", semester=4)  # Mengulang, nilai lebih baik
        
        ips = calculate_ips(mhs, 4)
        
        # Harus ambil nilai tertinggi (A = 4.0)
        # IPS = (3*4.0) / 3 = 4.0
        assert ips == 4.0


class TestPresensiValidation:
    """Test cases untuk presensi validation."""
    
    @pytest.fixture
    def manager(self):
        """Create temporary database manager."""
        db_path = "test_presensi.db"
        mgr = GradeAuditManager(db_path)
        
        # Setup test data
        mgr.tambah_mahasiswa("2106001", "Test Student", "Ilmu Komputer", "2021")
        mgr.tambah_mata_kuliah("CS101", "Algoritma", 3)
        
        yield mgr
        
        # Cleanup
        mgr.conn.close()
        if os.path.exists(db_path):
            os.remove(db_path)
    
    def test_presensi_100_persen(self, manager):
        """Test input nilai dengan presensi 100% - HARUS BERHASIL."""
        grade_id = manager.tambah_nilai(
            nim="2106001",
            kode_mk="CS101",
            semester=1,
            nilai_huruf="A",
            nilai_angka=4.0,
            changed_by="dosen_test",
            presensi=100.0
        )
        
        assert grade_id > 0
    
    def test_presensi_75_persen(self, manager):
        """Test input nilai dengan presensi tepat 75% - HARUS BERHASIL."""
        grade_id = manager.tambah_nilai(
            nim="2106001",
            kode_mk="CS101",
            semester=2,
            nilai_huruf="B",
            nilai_angka=3.0,
            changed_by="dosen_test",
            presensi=75.0
        )
        
        assert grade_id > 0
    
    def test_presensi_kurang_dari_75_persen(self, manager):
        """Test input nilai dengan presensi <75% - HARUS GAGAL."""
        with pytest.raises(ValueError) as excinfo:
            manager.tambah_nilai(
                nim="2106001",
                kode_mk="CS101",
                semester=3,
                nilai_huruf="C",
                nilai_angka=2.0,
                changed_by="dosen_test",
                presensi=74.9  # Kurang dari 75%
            )
        
        assert "PRESENSI TIDAK MEMENUHI SYARAT" in str(excinfo.value)
        assert "74.9%" in str(excinfo.value)
        assert "75.0%" in str(excinfo.value)
    
    def test_presensi_50_persen(self, manager):
        """Test input nilai dengan presensi 50% - HARUS GAGAL."""
        with pytest.raises(ValueError) as excinfo:
            manager.tambah_nilai(
                nim="2106001",
                kode_mk="CS101",
                semester=4,
                nilai_huruf="D",
                nilai_angka=1.0,
                changed_by="dosen_test",
                presensi=50.0
            )
        
        assert "PRESENSI TIDAK MEMENUHI SYARAT" in str(excinfo.value)
    
    def test_presensi_0_persen(self, manager):
        """Test input nilai dengan presensi 0% - HARUS GAGAL."""
        with pytest.raises(ValueError) as excinfo:
            manager.tambah_nilai(
                nim="2106001",
                kode_mk="CS101",
                semester=5,
                nilai_huruf="E",
                nilai_angka=0.0,
                changed_by="dosen_test",
                presensi=0.0
            )
        
        assert "PRESENSI TIDAK MEMENUHI SYARAT" in str(excinfo.value)


class TestIntegrationIPSdanIPK:
    """Test integrasi antara IPS dan IPK."""
    
    def test_ipk_vs_ips_per_semester(self):
        """Test bahwa IPK adalah rata-rata dari semua semester."""
        mhs = Mahasiswa("Integration Test", 4)
        
        # Semester 1: IPS = 3.0
        mhs.tambah_nilai("MK1", 3, 3.0, "B", semester=1)
        mhs.tambah_nilai("MK2", 3, 3.0, "B", semester=1)
        
        # Semester 2: IPS = 4.0
        mhs.tambah_nilai("MK3", 3, 4.0, "A", semester=2)
        mhs.tambah_nilai("MK4", 3, 4.0, "A", semester=2)
        
        # Semester 3: IPS = 2.0
        mhs.tambah_nilai("MK5", 3, 2.0, "C", semester=3)
        mhs.tambah_nilai("MK6", 3, 2.0, "C", semester=3)
        
        ips1 = calculate_ips(mhs, 1)
        ips2 = calculate_ips(mhs, 2)
        ips3 = calculate_ips(mhs, 3)
        ipk = calculate_ipk(mhs)
        
        assert ips1 == 3.0
        assert ips2 == 4.0
        assert ips3 == 2.0
        
        # IPK = (6*3.0 + 6*4.0 + 6*2.0) / 18 = 54/18 = 3.0
        assert ipk == 3.0


if __name__ == "__main__":
    print("="*70)
    print("UNIT TESTS - MISSING FEATURES")
    print("="*70)
    
    print("\n1. Testing calculate_ips()...")
    print("-"*70)
    pytest.main([__file__, "-v", "-k", "TestCalculateIPS"])
    
    print("\n2. Testing Presensi Validation...")
    print("-"*70)
    pytest.main([__file__, "-v", "-k", "TestPresensiValidation"])
    
    print("\n3. Testing Integration IPS dan IPK...")
    print("-"*70)
    pytest.main([__file__, "-v", "-k", "TestIntegrationIPSdanIPK"])
    
    print("\n" + "="*70)
    print("TESTS COMPLETE")
    print("="*70)
