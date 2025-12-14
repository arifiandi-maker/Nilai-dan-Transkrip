"""
DEMO INTEGRASI LENGKAP: Grade Audit System
==========================================
Demonstrasi lengkap sistem audit dengan berbagai skenario real-world.
"""

from grade_audit_manager import GradeAuditManager
import time


def demo_full_workflow():
    """Demo complete workflow dari mahasiswa baru sampai update nilai."""
    
    print("="*80)
    print("DEMO: COMPLETE WORKFLOW - GRADE AUDIT SYSTEM")
    print("="*80)
    
    with GradeAuditManager("demo_full_workflow.db") as manager:
        
        # Scenario 1: Setup Initial Data
        print("\n📚 SCENARIO 1: SETUP DATA AWAL")
        print("-"*80)
        
        # Tambah mahasiswa
        print("\n1.1 Menambah Mahasiswa...")
        manager.tambah_mahasiswa("2106101", "Rizki Pratama", "Ilmu Komputer", "2021")
        manager.tambah_mahasiswa("2106102", "Siti Aminah", "Sistem Informasi", "2021")
        manager.tambah_mahasiswa("2106103", "Budi Santoso", "Teknik Informatika", "2021")
        print("✓ 3 mahasiswa ditambahkan")
        
        # Tambah mata kuliah
        print("\n1.2 Menambah Mata Kuliah...")
        manager.tambah_mata_kuliah("CS1101", "Algoritma dan Pemrograman", 3)
        manager.tambah_mata_kuliah("CS1102", "Struktur Data", 4)
        manager.tambah_mata_kuliah("CS1103", "Basis Data", 4)
        manager.tambah_mata_kuliah("CS1104", "Pemrograman Berorientasi Objek", 3)
        manager.tambah_mata_kuliah("CS1105", "Sistem Operasi", 3)
        print("✓ 5 mata kuliah ditambahkan")
        
        # Scenario 2: Input Nilai Semester 1
        print("\n\n📝 SCENARIO 2: INPUT NILAI SEMESTER 1")
        print("-"*80)
        
        # Rizki - Semester 1 (nilai kurang bagus)
        print("\n2.1 Input nilai Rizki Pratama (Semester 1)...")
        manager.tambah_nilai("2106101", "CS1101", 1, "C", 2.0, "dosen_andi")
        manager.tambah_nilai("2106101", "CS1102", 1, "BC", 2.5, "dosen_andi")
        manager.tambah_nilai("2106101", "CS1103", 1, "D", 1.0, "dosen_andi")
        print("✓ 3 nilai ditambahkan (IPK rendah)")
        
        # Siti - Semester 1 (nilai bagus)
        print("\n2.2 Input nilai Siti Aminah (Semester 1)...")
        manager.tambah_nilai("2106102", "CS1101", 1, "A", 4.0, "dosen_andi")
        manager.tambah_nilai("2106102", "CS1102", 1, "AB", 3.5, "dosen_andi")
        manager.tambah_nilai("2106102", "CS1103", 1, "A", 4.0, "dosen_andi")
        print("✓ 3 nilai ditambahkan (IPK tinggi)")
        
        time.sleep(1)  # Simulasi delay waktu
        
        # Scenario 3: Review & Perbaikan Nilai
        print("\n\n🔍 SCENARIO 3: REVIEW & PERBAIKAN NILAI")
        print("-"*80)
        
        # Koreksi nilai Rizki setelah review
        print("\n3.1 Koreksi nilai Rizki setelah review tugas tambahan...")
        manager.update_nilai(
            "2106101", "CS1101", 1,
            "B", 3.0,
            changed_by="dosen_andi",
            reason="Nilai tugas tambahan dikumpulkan"
        )
        
        manager.update_nilai(
            "2106101", "CS1102", 1,
            "B", 3.0,
            changed_by="dosen_andi",
            reason="Perbaikan nilai setelah ujian susulan"
        )
        
        manager.update_nilai(
            "2106101", "CS1103", 1,
            "C", 2.0,
            changed_by="dosen_andi",
            reason="Nilai proyek akhir"
        )
        print("✓ 3 nilai diupdate (semua naik)")
        
        time.sleep(1)
        
        # Scenario 4: Kesalahan Input & Koreksi
        print("\n\n⚠️ SCENARIO 4: KESALAHAN INPUT & KOREKSI")
        print("-"*80)
        
        # Input nilai salah
        print("\n4.1 Input nilai Budi (salah ketik)...")
        manager.tambah_nilai("2106103", "CS1101", 1, "E", 0.0, "dosen_budi")
        print("✓ Nilai E (0.0) diinput - SALAH!")
        
        time.sleep(0.5)
        
        # Koreksi cepat
        print("\n4.2 Koreksi kesalahan input...")
        manager.update_nilai(
            "2106103", "CS1101", 1,
            "A", 4.0,
            changed_by="dosen_budi",
            reason="KOREKSI: Kesalahan input, seharusnya A bukan E"
        )
        print("✓ Nilai dikoreksi E → A")
        
        # Scenario 5: Multiple Updates
        print("\n\n🔄 SCENARIO 5: MULTIPLE UPDATES (MAHASISWA MENGULANG)")
        print("-"*80)
        
        print("\n5.1 Mahasiswa mengulang mata kuliah...")
        
        # Budi mengulang mata kuliah
        manager.tambah_nilai("2106103", "CS1102", 1, "D", 1.0, "dosen_andi")
        print("  • Nilai awal: D (1.0)")
        
        time.sleep(0.5)
        
        # Semester 2 - mengulang
        manager.tambah_nilai("2106103", "CS1102", 2, "B", 3.0, "dosen_andi")
        print("  • Mengulang semester 2: B (3.0)")
        print("✓ Nilai meningkat dari D ke B")
        
        # Scenario 6: View Audit Trail
        print("\n\n📊 SCENARIO 6: AUDIT TRAIL & ANALYTICS")
        print("-"*80)
        
        # Riwayat Rizki
        print("\n6.1 Riwayat Perubahan - Rizki Pratama")
        print("─"*80)
        manager.print_history_table("2106101")
        
        # Summary perubahan
        print("\n6.2 Summary Perubahan Semua Mahasiswa")
        print("─"*80)
        summary = manager.get_change_summary()
        for s in summary:
            if s['jumlah_update'] > 0:
                print(f"  {s['nama_mahasiswa']} ({s['nim']})")
                print(f"    - Total perubahan: {s['jumlah_update']} updates")
                print(f"    - Nilai baru: {s['jumlah_nilai_baru']}")
                print(f"    - Dihapus: {s['jumlah_delete']}")
        
        # Nilai yang naik
        print("\n6.3 Daftar Nilai Yang Naik")
        print("─"*80)
        improvements = manager.get_grade_improvements("NAIK ↑")
        for imp in improvements:
            print(f"  ↑ {imp['nama_mahasiswa']}: {imp['kode_mk']} "
                  f"{imp['nilai_lama']} → {imp['nilai_baru']} "
                  f"(+{imp['perubahan']})")
        
        # Audit report lengkap
        print("\n6.4 Audit Report - Rizki Pratama")
        print("─"*80)
        report = manager.generate_audit_report("2106101")
        print(f"  Mahasiswa: {report['mahasiswa']['nama']}")
        print(f"  Program Studi: {report['mahasiswa']['prodi']}")
        print(f"  \n  📈 Statistics:")
        print(f"    • Total changes: {report['summary']['total_changes']}")
        print(f"    • New grades: {report['summary']['inserts']}")
        print(f"    • Updates: {report['summary']['updates']}")
        print(f"    • Improvements: {report['summary']['improvements']} 🎉")
        print(f"    • Degradations: {report['summary']['degradations']}")
        
        # Scenario 7: Audit Log Analysis
        print("\n\n🔍 SCENARIO 7: AUDIT LOG ANALYSIS")
        print("-"*80)
        
        print("\n7.1 Complete Audit Log (Latest 10)")
        print("─"*80)
        logs = manager.get_audit_log(limit=10)
        for log in logs:
            print(f"  [{log['timestamp']}] {log['action']}")
            print(f"    {log['mahasiswa']} - {log['mata_kuliah']}")
            print(f"    {log['detail_perubahan']}")
            print(f"    By: {log['user']} | Reason: {log['alasan']}")
            print()
        
        # Final Summary
        print("\n" + "="*80)
        print("✅ DEMO SELESAI - ALL SCENARIOS COMPLETED")
        print("="*80)
        print(f"\n📊 Final Statistics:")
        print(f"  • Database: demo_full_workflow.db")
        print(f"  • Mahasiswa: 3 students")
        print(f"  • Mata Kuliah: 5 courses")
        print(f"  • Total Audit Records: {len(logs)} (showing 10)")
        print(f"  • Grade Improvements: {len(improvements)} changes")
        
        print(f"\n💡 Audit Benefits Demonstrated:")
        print(f"  ✓ Automatic tracking of all grade changes")
        print(f"  ✓ Who changed what and when")
        print(f"  ✓ Reason for each change recorded")
        print(f"  ✓ Old and new values preserved")
        print(f"  ✓ Easy to identify improvements")
        print(f"  ✓ Compliance with academic audit requirements")
        
        print(f"\n📂 Files Generated:")
        print(f"  • demo_full_workflow.db - SQLite database with audit trail")
        
        print(f"\n🔗 Next Steps:")
        print(f"  1. Open database: sqlite3 demo_full_workflow.db")
        print(f"  2. Query views: SELECT * FROM v_grade_history_mahasiswa;")
        print(f"  3. Export audit: See README_GRADE_AUDIT.md")
        print(f"  4. Integrate with your system")
        
        print("\n" + "="*80)


if __name__ == "__main__":
    demo_full_workflow()
