"""
Grade Audit Manager - FIXED VERSION
====================================
Sistem manajemen audit trail untuk perubahan nilai mahasiswa.
Menggunakan SQLite dengan trigger otomatis untuk track semua perubahan.

Author: AI Assistant
Date: 2025-12-14
"""

import sqlite3
from typing import List, Dict, Optional
from datetime import datetime
from pathlib import Path
import json


class GradeAuditManager:
    """Manager untuk grade audit system dengan auto-tracking."""
    
    def __init__(self, db_path: str = "grade_audit.db"):
        """Inisialisasi database connection."""
        self.db_path = db_path
        self.conn: Optional[sqlite3.Connection] = None
        self._init_database()
    
    def _init_database(self):
        """Initialize database dan load schema."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        
        schema_path = Path(__file__).parent / "grade_audit_schema.sql"
        if schema_path.exists():
            with open(schema_path, 'r', encoding='utf-8') as f:
                schema_sql = f.read()
                self.conn.executescript(schema_sql)
                self.conn.commit()
                print(f"✓ Database initialized: {self.db_path}")
        else:
            print(f"⚠ Warning: Schema file not found: {schema_path}")

        # Migration: ensure 'presensi' column exists in 'grades'
        try:
            cur = self.conn.cursor()
            cur.execute("PRAGMA table_info(grades)")
            cols = [row[1] for row in cur.fetchall()]  # name column at index 1
            if 'presensi' not in cols:
                print("⚙️  Migrating: adding 'presensi' column to grades...")
                cur.execute(
                    "ALTER TABLE grades ADD COLUMN presensi REAL DEFAULT 100.0"
                )
                # SQLite doesn't support adding CHECK via ALTER for existing, but default applies
                self.conn.commit()
                print("✓ Migration complete: 'presensi' column added")
        except Exception as e:
            # Don't block startup; log migration error
            print(f"⚠ Migration check failed: {e}")
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            self.conn.close()
    
    # === MAHASISWA OPERATIONS ===
    
    def tambah_mahasiswa(self, nim: str, nama: str, prodi: str, angkatan: str) -> int:
        """Tambah mahasiswa baru."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO mahasiswa (nim, nama, program_studi, angkatan)
            VALUES (?, ?, ?, ?)
        """, (nim, nama, prodi, angkatan))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_mahasiswa(self, nim: str) -> Optional[Dict]:
        """Get mahasiswa by NIM."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM mahasiswa WHERE nim = ?", (nim,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    # === MATA KULIAH OPERATIONS ===
    
    def tambah_mata_kuliah(self, kode_mk: str, nama_mk: str, sks: int) -> int:
        """Tambah mata kuliah baru."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO mata_kuliah (kode_mk, nama_mk, sks)
            VALUES (?, ?, ?)
        """, (kode_mk, nama_mk, sks))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_mata_kuliah(self, kode_mk: str) -> Optional[Dict]:
        """Get mata kuliah by kode."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM mata_kuliah WHERE kode_mk = ?", (kode_mk,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    # === GRADE OPERATIONS (WITH AUTO AUDIT) ===
    
    def tambah_nilai(
        self, 
        nim: str, 
        kode_mk: str, 
        semester: int,
        nilai_huruf: str,
        nilai_angka: float,
        changed_by: str = "system",
        presensi: float = 100.0
    ) -> int:
        """
        Tambah nilai mahasiswa (will trigger INSERT audit automatically).
        
        Args:
            nim: NIM mahasiswa
            kode_mk: Kode mata kuliah
            semester: Semester (1-14)
            nilai_huruf: Nilai huruf (A/B/C/D/E)
            nilai_angka: Nilai angka (0.0-4.0)
            changed_by: User yang menginput
            presensi: Persentase kehadiran (0.0-100.0), default 100.0
        
        Returns:
            Grade ID
        
        Raises:
            ValueError: Jika presensi < 75% atau data tidak valid
        """
        # BUSINESS RULE: Presensi validation
        if presensi < 75.0:
            raise ValueError(
                f"❌ PRESENSI TIDAK MEMENUHI SYARAT!\n"
                f"   Presensi: {presensi:.1f}%\n"
                f"   Minimal: 75.0%\n"
                f"   Mahasiswa tidak dapat mengikuti ujian.\n"
                f"   Nilai tidak dapat diinput."
            )
        
        mahasiswa = self.get_mahasiswa(nim)
        mata_kuliah = self.get_mata_kuliah(kode_mk)
        
        if not mahasiswa:
            raise ValueError(f"Mahasiswa dengan NIM {nim} tidak ditemukan")
        if not mata_kuliah:
            raise ValueError(f"Mata kuliah {kode_mk} tidak ditemukan")
        
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO grades 
            (mahasiswa_id, mata_kuliah_id, semester, nilai_huruf, nilai_angka, presensi, updated_by)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (mahasiswa['id'], mata_kuliah['id'], semester, nilai_huruf, nilai_angka, presensi, changed_by))
        
        self.conn.commit()
        grade_id = cursor.lastrowid
        
        print(f"✓ Nilai ditambahkan: {nim} - {kode_mk} = {nilai_huruf} (Grade ID: {grade_id})")
        print(f"  Presensi: {presensi:.1f}% ✅")
        print(f"  → Audit record created automatically by trigger")
        
        return grade_id
    
    def update_nilai(
        self,
        nim: str,
        kode_mk: str,
        semester: int,
        nilai_huruf_baru: str,
        nilai_angka_baru: float,
        changed_by: str,
        reason: str = "Grade correction"
    ) -> bool:
        """Update nilai mahasiswa (will trigger UPDATE audit automatically)."""
        mahasiswa = self.get_mahasiswa(nim)
        mata_kuliah = self.get_mata_kuliah(kode_mk)
        
        if not mahasiswa or not mata_kuliah:
            return False
        
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM grades
            WHERE mahasiswa_id = ? AND mata_kuliah_id = ? AND semester = ?
        """, (mahasiswa['id'], mata_kuliah['id'], semester))
        
        current = cursor.fetchone()
        if not current:
            print(f"✗ Nilai tidak ditemukan untuk update")
            return False
        
        old_nilai = f"{current['nilai_huruf']} ({current['nilai_angka']})"
        new_nilai = f"{nilai_huruf_baru} ({nilai_angka_baru})"
        
        cursor.execute("""
            UPDATE grades
            SET nilai_huruf = ?, nilai_angka = ?, updated_by = ?
            WHERE id = ?
        """, (nilai_huruf_baru, nilai_angka_baru, changed_by, current['id']))
        
        cursor.execute("""
            UPDATE grade_history
            SET reason = ?
            WHERE grade_id = ? AND changed_at = (
                SELECT MAX(changed_at) FROM grade_history WHERE grade_id = ?
            )
        """, (reason, current['id'], current['id']))
        
        self.conn.commit()
        
        print(f"✓ Nilai diupdate: {nim} - {kode_mk}")
        print(f"  {old_nilai} → {new_nilai}")
        print(f"  Changed by: {changed_by}, Reason: {reason}")
        print(f"  → Audit record created automatically by trigger")
        
        return True
    
    # === AUDIT QUERIES ===
    
    def get_history_mahasiswa(self, nim: str) -> List[Dict]:
        """Lihat riwayat perubahan nilai mahasiswa (uses view)."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM v_grade_history_mahasiswa
            WHERE nim = ?
            ORDER BY changed_at DESC
        """, (nim,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_change_summary(self) -> List[Dict]:
        """Get summary perubahan semua mahasiswa."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM v_grade_change_summary")
        return [dict(row) for row in cursor.fetchall()]
    
    def get_grade_improvements(self, status_filter: Optional[str] = None) -> List[Dict]:
        """Get daftar perubahan nilai naik/turun."""
        cursor = self.conn.cursor()
        if status_filter:
            cursor.execute("""
                SELECT * FROM v_grade_improvements
                WHERE status = ?
                ORDER BY changed_at DESC
            """, (status_filter,))
        else:
            cursor.execute("SELECT * FROM v_grade_improvements")
        return [dict(row) for row in cursor.fetchall()]
    
    def get_audit_log(self, limit: int = 50) -> List[Dict]:
        """Get audit log lengkap."""
        cursor = self.conn.cursor()
        cursor.execute(f"SELECT * FROM v_audit_log_full LIMIT {limit}")
        return [dict(row) for row in cursor.fetchall()]
    
    def generate_audit_report(self, nim: str) -> Dict:
        """Generate comprehensive audit report untuk mahasiswa."""
        mahasiswa = self.get_mahasiswa(nim)
        if not mahasiswa:
            return {"error": f"Mahasiswa {nim} tidak ditemukan"}
        
        history = self.get_history_mahasiswa(nim)
        
        total_changes = len(history)
        updates = len([h for h in history if h['change_type'] == 'UPDATE'])
        inserts = len([h for h in history if h['change_type'] == 'INSERT'])
        deletes = len([h for h in history if h['change_type'] == 'DELETE'])
        
        # Count improvements/degradations (handle None values)
        improvements = sum(1 for h in history if h.get('nilai_diff') is not None and h['nilai_diff'] > 0)
        degradations = sum(1 for h in history if h.get('nilai_diff') is not None and h['nilai_diff'] < 0)
        
        report = {
            "mahasiswa": {
                "nim": mahasiswa['nim'],
                "nama": mahasiswa['nama'],
                "prodi": mahasiswa['program_studi'],
                "angkatan": mahasiswa['angkatan']
            },
            "summary": {
                "total_changes": total_changes,
                "inserts": inserts,
                "updates": updates,
                "deletes": deletes,
                "improvements": improvements,
                "degradations": degradations
            },
            "history": history[:20]
        }
        
        return report
    
    def get_ips_semester(self, nim: str, semester: int) -> float:
        """
        Calculate IPS (Indeks Prestasi Semester) untuk semester tertentu.
        
        Args:
            nim: NIM mahasiswa
            semester: Nomor semester (1-14)
        
        Returns:
            IPS semester (0.0-4.0)
        """
        from mahasiswa import Mahasiswa, calculate_ips
        
        mahasiswa_data = self.get_mahasiswa(nim)
        if not mahasiswa_data:
            return 0.0
        
        # Get all grades for this semester
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT 
                mk.nama_mk,
                mk.sks,
                g.nilai_huruf,
                g.nilai_angka,
                g.semester
            FROM grades g
            JOIN mata_kuliah mk ON g.mata_kuliah_id = mk.id
            WHERE g.mahasiswa_id = ? AND g.semester = ?
            ORDER BY mk.nama_mk
        """, (mahasiswa_data['id'], semester))
        
        grades = cursor.fetchall()
        
        if not grades:
            return 0.0
        
        # Create Mahasiswa object and populate with semester grades
        mhs = Mahasiswa(mahasiswa_data['nama'], semester)
        for grade in grades:
            mhs.tambah_nilai(
                matakuliah=grade['nama_mk'],
                sks=grade['sks'],
                nilai_angka=grade['nilai_angka'],
                nilai_huruf=grade['nilai_huruf'],
                semester=grade['semester']
            )
        
        # Calculate IPS
        ips = calculate_ips(mhs, semester)
        return ips
    
    def print_history_table(self, nim: str):
        """Print formatted history table untuk mahasiswa."""
        history = self.get_history_mahasiswa(nim)
        
        if not history:
            print(f"Tidak ada riwayat perubahan untuk NIM {nim}")
            return
        
        print(f"\n{'='*100}")
        print(f"RIWAYAT PERUBAHAN NILAI - {history[0]['nama_mahasiswa']} ({nim})")
        print(f"{'='*100}")
        print(f"{'Tanggal':<20} {'Mata Kuliah':<30} {'Lama':<8} {'Baru':<8} {'Diff':<6} {'User':<15}")
        print(f"{'-'*100}")
        
        for h in history:
            tanggal = h['changed_at'][:19] if h['changed_at'] else '-'
            mk = f"{h['kode_mk']} ({h['semester']})"
            old = f"{h['old_nilai_huruf'] or '-'}/{h['old_nilai_angka'] or '-'}"
            new = f"{h['new_nilai_huruf'] or '-'}/{h['new_nilai_angka'] or '-'}"
            diff = f"{h['nilai_diff'] or 0:+.2f}"
            user = h['changed_by'][:15]
            
            print(f"{tanggal:<20} {mk:<30} {old:<8} {new:<8} {diff:<6} {user:<15}")
        
        print(f"{'='*100}\n")


# === DEMO ===

if __name__ == "__main__":
    print("="*60)
    print("GRADE AUDIT SYSTEM DEMO")
    print("="*60)
    
    with GradeAuditManager("grade_audit_demo.db") as manager:
        
        print("\n1. MENAMBAH MAHASISWA")
        print("-"*60)
        manager.tambah_mahasiswa("2106001", "Alice Chen", "Ilmu Komputer", "2021")
        
        print("\n2. MENAMBAH MATA KULIAH")
        print("-"*60)
        manager.tambah_mata_kuliah("CS101", "Algoritma", 3)
        manager.tambah_mata_kuliah("CS102", "Struktur Data", 4)
        
        print("\n3. MENAMBAH NILAI (AUTO AUDIT INSERT)")
        print("-"*60)
        manager.tambah_nilai("2106001", "CS101", 1, "B", 3.0, "dosen_andi")
        manager.tambah_nilai("2106001", "CS102", 1, "C", 2.0, "dosen_andi")
        
        print("\n4. UPDATE NILAI (AUTO AUDIT UPDATE)")
        print("-"*60)
        manager.update_nilai("2106001", "CS101", 1, "A", 4.0, "dosen_andi", "Perbaikan nilai setelah review")
        manager.update_nilai("2106001", "CS102", 1, "AB", 3.5, "dosen_andi", "Nilai tugas tambahan")
        
        print("\n5. RIWAYAT PERUBAHAN MAHASISWA")
        print("-"*60)
        manager.print_history_table("2106001")
        
        print("\n6. NILAI YANG NAIK")
        print("-"*60)
        improvements = manager.get_grade_improvements("NAIK ↑")
        for imp in improvements:
            print(f"  • {imp['nama_mahasiswa']} - {imp['kode_mk']}: "
                  f"{imp['nilai_lama']} → {imp['nilai_baru']} (+{imp['perubahan']})")
        
        print("\n7. AUDIT REPORT")
        print("-"*60)
        report = manager.generate_audit_report("2106001")
        print(f"Mahasiswa: {report['mahasiswa']['nama']}")
        print(f"Total Changes: {report['summary']['total_changes']}")
        print(f"  - Inserts: {report['summary']['inserts']}")
        print(f"  - Updates: {report['summary']['updates']}")
        print(f"  - Improvements: {report['summary']['improvements']}")
        print(f"  - Degradations: {report['summary']['degradations']}")
        
        print("\n" + "="*60)
        print("✓ DEMO SELESAI")
        print("="*60)
        print(f"\nDatabase: grade_audit_demo.db")
        print("Query examples:")
        print("  SELECT * FROM v_grade_history_mahasiswa;")
        print("  SELECT * FROM v_audit_log_full;")
