"""
QUICK START GUIDE - Grade Audit System
======================================

✓ DEMO BERHASIL! Database grade_audit_demo.db sudah dibuat.

CARA MENGGUNAKAN:
================

1. IMPORT MODULE
----------------
from grade_audit_manager import GradeAuditManager

2. BASIC USAGE
--------------
with GradeAuditManager("my_grades.db") as manager:
    # Tambah mahasiswa
    manager.tambah_mahasiswa("2106001", "Budi", "Ilmu Komputer", "2021")
    
    # Tambah mata kuliah
    manager.tambah_mata_kuliah("CS101", "Algoritma", 3)
    
    # Tambah nilai (auto audit INSERT)
    manager.tambah_nilai("2106001", "CS101", 1, "B", 3.0, "dosen_andi")
    
    # Update nilai (auto audit UPDATE) ⭐
    manager.update_nilai(
        "2106001", "CS101", 1,
        "A", 4.0,
        changed_by="dosen_andi",
        reason="Perbaikan setelah review"
    )
    
    # Lihat riwayat
    manager.print_history_table("2106001")

3. QUERY AUDIT
--------------
# Riwayat mahasiswa
history = manager.get_history_mahasiswa("2106001")

# Summary perubahan
summary = manager.get_change_summary()

# Nilai yang naik
improvements = manager.get_grade_improvements("NAIK ↑")

# Audit log lengkap
logs = manager.get_audit_log(limit=50)

# Generate report
report = manager.generate_audit_report("2106001")

4. SQL QUERIES
--------------
# Buka database dengan SQLite browser atau:
sqlite3 grade_audit_demo.db

# View riwayat per mahasiswa
SELECT * FROM v_grade_history_mahasiswa WHERE nim = '2106001';

# View perubahan 7 hari terakhir
SELECT * FROM v_audit_log_full 
WHERE timestamp >= datetime('now', '-7 days');

# View siapa yang paling sering edit
SELECT * FROM v_top_editors;

# View nilai yang naik
SELECT * FROM v_grade_improvements WHERE status = 'NAIK ↑';

5. FITUR OTOMATIS
-----------------
✓ Trigger INSERT - Track nilai baru
✓ Trigger UPDATE - Track perubahan nilai ⭐ (MAIN REQUIREMENT)
✓ Trigger DELETE - Track penghapusan nilai

Semua trigger OTOMATIS! Tidak perlu manual insert ke grade_history.

6. VIEWS YANG TERSEDIA
-----------------------
✓ v_grade_history_mahasiswa  - Riwayat per mahasiswa
✓ v_grade_change_summary     - Summary perubahan
✓ v_grade_improvements       - Nilai naik/turun
✓ v_audit_log_full           - Complete audit log
✓ v_top_editors              - Editor statistics

7. TABEL UTAMA
--------------
✓ mahasiswa         - Data mahasiswa
✓ mata_kuliah       - Data mata kuliah
✓ grades            - Nilai mahasiswa (WITH TRIGGERS)
✓ grade_history     - Audit trail (AUTO POPULATED)

SCHEMA LENGKAP:
==============
File: grade_audit_schema.sql
- CREATE TABLE statements
- CREATE TRIGGER statements (3 triggers)
- CREATE VIEW statements (5 views)
- Sample data & utility queries

PYTHON API:
===========
File: grade_audit_manager.py
Class: GradeAuditManager

Methods:
- tambah_mahasiswa()
- tambah_mata_kuliah()
- tambah_nilai()        → triggers INSERT audit
- update_nilai()        → triggers UPDATE audit ⭐
- get_history_mahasiswa()
- get_change_summary()
- get_grade_improvements()
- get_audit_log()
- generate_audit_report()
- print_history_table()

DEMO RESULTS:
=============
Database: grade_audit_demo.db

Mahasiswa: Alice Chen (2106001)
- CS101: B → A (naik +1.0) ✓
- CS102: C → AB (naik +1.5) ✓

Total Changes: 4
- Inserts: 2
- Updates: 2
- Improvements: 2
- Degradations: 0

All changes tracked automatically! ✓

REQUIREMENTS MET:
=================
✅ Tabel grade_history dengan kolom:
   - id, grade_id, old_value, new_value
   - changed_by, changed_at, reason

✅ Trigger audit untuk setiap UPDATE:
   - Otomatis insert ke grade_history
   - Track old & new values
   - Record changed_by & timestamp

✅ View riwayat per mahasiswa:
   - v_grade_history_mahasiswa (MAIN)
   - Plus 4 views lainnya untuk analytics

NEXT STEPS:
===========
1. Review file README_GRADE_AUDIT.md untuk dokumentasi lengkap
2. Customize reason field untuk setiap update
3. Add IP address tracking (optional)
4. Integrate dengan sistem authentication
5. Setup regular backup untuk audit data

TIPS:
=====
- Selalu isi parameter 'reason' saat update nilai
- Gunakan username/email real di 'changed_by'
- Review audit log secara berkala
- Backup database grade_history
- Limit access UPDATE hanya untuk authorized users

FILES:
======
✓ grade_audit_schema.sql      - Database schema
✓ grade_audit_manager.py       - Python API
✓ README_GRADE_AUDIT.md        - Full documentation
✓ QUICKSTART_GRADE_AUDIT.py    - This file
✓ grade_audit_demo.db          - Demo database

CONTACT:
========
For support atau customization, refer to README_GRADE_AUDIT.md

Happy Auditing! 🎯
"""

print(__doc__)
