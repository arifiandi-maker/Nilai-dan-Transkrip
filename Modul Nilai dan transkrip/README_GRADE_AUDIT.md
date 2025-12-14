# Grade Audit System - Database Documentation

## 📋 Overview

Sistem audit trail lengkap untuk tracking semua perubahan nilai mahasiswa dengan trigger otomatis SQLite. Setiap INSERT, UPDATE, dan DELETE pada tabel `grades` akan otomatis tercatat di `grade_history`.

## 🗄️ Database Schema

### 1. Tabel Utama

#### `mahasiswa`
```sql
CREATE TABLE mahasiswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nim VARCHAR(20) UNIQUE NOT NULL,
    nama VARCHAR(100) NOT NULL,
    program_studi VARCHAR(100) NOT NULL,
    angkatan VARCHAR(4) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### `mata_kuliah`
```sql
CREATE TABLE mata_kuliah (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kode_mk VARCHAR(20) UNIQUE NOT NULL,
    nama_mk VARCHAR(200) NOT NULL,
    sks INTEGER NOT NULL CHECK(sks >= 1 AND sks <= 4),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### `grades`
```sql
CREATE TABLE grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mahasiswa_id INTEGER NOT NULL,
    mata_kuliah_id INTEGER NOT NULL,
    semester INTEGER NOT NULL CHECK(semester >= 1 AND semester <= 14),
    nilai_huruf VARCHAR(2) NOT NULL CHECK(nilai_huruf IN ('A', 'AB', 'B', 'BC', 'C', 'D', 'E')),
    nilai_angka DECIMAL(3,2) NOT NULL CHECK(nilai_angka >= 0.0 AND nilai_angka <= 4.0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100) DEFAULT 'system',
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id) ON DELETE CASCADE,
    FOREIGN KEY (mata_kuliah_id) REFERENCES mata_kuliah(id) ON DELETE CASCADE,
    UNIQUE(mahasiswa_id, mata_kuliah_id, semester)
);
```

### 2. Tabel Audit

#### `grade_history` ⭐ **CORE TABLE**
```sql
CREATE TABLE grade_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    grade_id INTEGER NOT NULL,
    mahasiswa_id INTEGER NOT NULL,
    mata_kuliah_id INTEGER NOT NULL,
    semester INTEGER NOT NULL,
    
    -- Old values (before change)
    old_nilai_huruf VARCHAR(2),
    old_nilai_angka DECIMAL(3,2),
    
    -- New values (after change)
    new_nilai_huruf VARCHAR(2),
    new_nilai_angka DECIMAL(3,2),
    
    -- Audit information
    changed_by VARCHAR(100) NOT NULL,
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    reason TEXT,
    change_type VARCHAR(20) DEFAULT 'UPDATE' CHECK(change_type IN ('INSERT', 'UPDATE', 'DELETE')),
    
    -- Optional metadata
    ip_address VARCHAR(45),
    user_agent TEXT,
    
    FOREIGN KEY (grade_id) REFERENCES grades(id) ON DELETE CASCADE,
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id) ON DELETE CASCADE,
    FOREIGN KEY (mata_kuliah_id) REFERENCES mata_kuliah(id) ON DELETE CASCADE
);
```

**Indexes:**
- `idx_grade_history_grade_id` - Query riwayat per grade
- `idx_grade_history_mahasiswa_id` - Query riwayat per mahasiswa
- `idx_grade_history_changed_at` - Query chronological
- `idx_grade_history_changed_by` - Query per user/editor

## 🔄 Database Triggers

### 1. Trigger INSERT Audit
```sql
CREATE TRIGGER trg_grades_insert_audit
AFTER INSERT ON grades
FOR EACH ROW
BEGIN
    INSERT INTO grade_history (
        grade_id, mahasiswa_id, mata_kuliah_id, semester,
        old_nilai_huruf, old_nilai_angka,
        new_nilai_huruf, new_nilai_angka,
        changed_by, change_type, reason
    ) VALUES (
        NEW.id, NEW.mahasiswa_id, NEW.mata_kuliah_id, NEW.semester,
        NULL, NULL,
        NEW.nilai_huruf, NEW.nilai_angka,
        NEW.updated_by, 'INSERT', 'Initial grade entry'
    );
END;
```

### 2. Trigger UPDATE Audit ⭐ **MAIN REQUIREMENT**
```sql
CREATE TRIGGER trg_grades_update_audit
AFTER UPDATE ON grades
FOR EACH ROW
WHEN OLD.nilai_huruf != NEW.nilai_huruf 
   OR OLD.nilai_angka != NEW.nilai_angka
BEGIN
    UPDATE grades 
    SET updated_at = CURRENT_TIMESTAMP
    WHERE id = NEW.id;
    
    INSERT INTO grade_history (
        grade_id, mahasiswa_id, mata_kuliah_id, semester,
        old_nilai_huruf, old_nilai_angka,
        new_nilai_huruf, new_nilai_angka,
        changed_by, change_type, reason
    ) VALUES (
        NEW.id, NEW.mahasiswa_id, NEW.mata_kuliah_id, NEW.semester,
        OLD.nilai_huruf, OLD.nilai_angka,
        NEW.nilai_huruf, NEW.nilai_angka,
        NEW.updated_by, 'UPDATE', 'Grade value changed'
    );
END;
```

### 3. Trigger DELETE Audit
```sql
CREATE TRIGGER trg_grades_delete_audit
BEFORE DELETE ON grades
FOR EACH ROW
BEGIN
    INSERT INTO grade_history (
        grade_id, mahasiswa_id, mata_kuliah_id, semester,
        old_nilai_huruf, old_nilai_angka,
        new_nilai_huruf, new_nilai_angka,
        changed_by, change_type, reason
    ) VALUES (
        OLD.id, OLD.mahasiswa_id, OLD.mata_kuliah_id, OLD.semester,
        OLD.nilai_huruf, OLD.nilai_angka,
        NULL, NULL,
        OLD.updated_by, 'DELETE', 'Grade record deleted'
    );
END;
```

## 📊 Views (Query Helpers)

### 1. `v_grade_history_mahasiswa` ⭐ **MAIN VIEW**
Riwayat perubahan per mahasiswa dengan detail lengkap
```sql
SELECT * FROM v_grade_history_mahasiswa 
WHERE nim = '2106123456'
ORDER BY changed_at DESC;
```

**Kolom:**
- `history_id`, `changed_at`, `change_type`
- `nim`, `nama_mahasiswa`
- `kode_mk`, `nama_mk`, `sks`, `semester`
- `old_nilai_huruf`, `old_nilai_angka`
- `new_nilai_huruf`, `new_nilai_angka`
- `nilai_diff` - Selisih nilai angka
- `mutu_diff` - Selisih mutu (SKS × nilai)
- `changed_by`, `reason`, `ip_address`

### 2. `v_grade_change_summary`
Summary jumlah perubahan per mahasiswa
```sql
SELECT * FROM v_grade_change_summary 
ORDER BY jumlah_update DESC;
```

**Kolom:**
- `nim`, `nama_mahasiswa`
- `jumlah_nilai_berubah` - Total grade ID yang pernah berubah
- `jumlah_nilai_baru` - Count INSERT
- `jumlah_update` - Count UPDATE
- `jumlah_delete` - Count DELETE
- `perubahan_pertama`, `perubahan_terakhir` - Timestamps
- `jumlah_editor` - Berapa orang yang edit

### 3. `v_grade_improvements`
Perubahan nilai naik/turun dengan label
```sql
-- Nilai yang naik
SELECT * FROM v_grade_improvements 
WHERE status = 'NAIK ↑'
ORDER BY perubahan DESC;

-- Nilai yang turun
SELECT * FROM v_grade_improvements 
WHERE status = 'TURUN ↓';
```

**Kolom:**
- `nim`, `nama_mahasiswa`
- `kode_mk`, `nama_mk`, `semester`
- `nilai_lama` - Format "A (4.0)"
- `nilai_baru` - Format "AB (3.5)"
- `perubahan` - Numeric difference
- `status` - "NAIK ↑" / "TURUN ↓" / "TETAP ="
- `changed_at`, `changed_by`, `reason`

### 4. `v_audit_log_full`
Log audit chronological lengkap
```sql
SELECT * FROM v_audit_log_full 
LIMIT 50;
```

**Kolom:**
- `id`, `timestamp`, `action` (INSERT/UPDATE/DELETE)
- `nim`, `mahasiswa`, `mata_kuliah`, `semester`
- `detail_perubahan` - Human-readable change description
- `user`, `alasan`, `ip_address`

### 5. `v_top_editors`
Siapa yang paling sering edit nilai
```sql
SELECT * FROM v_top_editors;
```

**Kolom:**
- `editor` - Username/email
- `total_changes` - Total semua operasi
- `inserts`, `updates`, `deletes` - Breakdown per tipe
- `mahasiswa_affected` - Berapa mahasiswa yang terpengaruh
- `first_change`, `last_change` - Timestamps

## 🐍 Python API Usage

### Basic Operations

```python
from grade_audit_manager import GradeAuditManager

with GradeAuditManager("grades.db") as manager:
    # 1. Tambah mahasiswa
    manager.tambah_mahasiswa("2106001", "Alice", "CS", "2021")
    
    # 2. Tambah mata kuliah
    manager.tambah_mata_kuliah("CS101", "Algoritma", 3)
    
    # 3. Tambah nilai (auto INSERT audit)
    manager.tambah_nilai(
        nim="2106001",
        kode_mk="CS101",
        semester=1,
        nilai_huruf="B",
        nilai_angka=3.0,
        changed_by="dosen_andi"
    )
    
    # 4. Update nilai (auto UPDATE audit)
    manager.update_nilai(
        nim="2106001",
        kode_mk="CS101",
        semester=1,
        nilai_huruf_baru="A",
        nilai_angka_baru=4.0,
        changed_by="dosen_andi",
        reason="Perbaikan nilai setelah review"
    )
```

### Query Audit History

```python
# Riwayat mahasiswa
history = manager.get_history_mahasiswa("2106001")
for h in history:
    print(f"{h['changed_at']}: {h['kode_mk']} "
          f"{h['old_nilai_huruf']} → {h['new_nilai_huruf']}")

# Summary perubahan
summary = manager.get_change_summary()

# Nilai yang naik
improvements = manager.get_grade_improvements("NAIK ↑")

# Audit log
logs = manager.get_audit_log(limit=100)

# Generate report
report = manager.generate_audit_report("2106001")
print(f"Total changes: {report['summary']['total_changes']}")
print(f"Improvements: {report['summary']['improvements']}")

# Print formatted table
manager.print_history_table("2106001")
```

## 📈 Common Queries

### 1. Lihat semua perubahan mahasiswa X
```sql
SELECT * FROM v_grade_history_mahasiswa 
WHERE nim = '2106001'
ORDER BY changed_at DESC;
```

### 2. Lihat perubahan 7 hari terakhir
```sql
SELECT * FROM v_audit_log_full 
WHERE timestamp >= datetime('now', '-7 days')
ORDER BY timestamp DESC;
```

### 3. Mata kuliah yang paling sering diubah
```sql
SELECT 
    mk.kode_mk,
    mk.nama_mk,
    COUNT(*) as jumlah_perubahan
FROM grade_history h
JOIN mata_kuliah mk ON h.mata_kuliah_id = mk.id
WHERE h.change_type = 'UPDATE'
GROUP BY mk.id
ORDER BY jumlah_perubahan DESC;
```

### 4. Editor yang paling aktif hari ini
```sql
SELECT changed_by, COUNT(*) as changes_today
FROM grade_history
WHERE DATE(changed_at) = DATE('now')
GROUP BY changed_by
ORDER BY changes_today DESC;
```

### 5. Mahasiswa dengan nilai paling banyak naik
```sql
SELECT 
    nim,
    nama_mahasiswa,
    COUNT(*) as jumlah_perbaikan,
    SUM(perubahan) as total_kenaikan
FROM v_grade_improvements
WHERE status = 'NAIK ↑'
GROUP BY nim
ORDER BY total_kenaikan DESC;
```

## 🔒 Security & Compliance

### Audit Trail Benefits:
1. **Accountability**: Siapa yang edit nilai?
2. **Traceability**: Kapan perubahan terjadi?
3. **Reversibility**: Nilai lama masih tercatat
4. **Compliance**: Memenuhi requirement audit akademik
5. **Analysis**: Identifikasi pattern perubahan

### Best Practices:
1. **Mandatory Reason**: Selalu isi parameter `reason` saat update
2. **User Tracking**: Gunakan username/email real di `changed_by`
3. **IP Logging**: (Optional) Record IP address untuk security
4. **Regular Backup**: Backup database `grade_history` secara teratur
5. **Access Control**: Limit akses UPDATE hanya untuk authorized users

## 🚀 Demo

Run the demo:
```bash
python grade_audit_manager.py
```

Output:
```
✓ Nilai ditambahkan: 2106001 - CS101 = B (Grade ID: 1)
  → Audit record created automatically by trigger

✓ Nilai diupdate: 2106001 - CS101
  B (3) → A (4.0)
  Changed by: dosen_andi
  Reason: Perbaikan nilai setelah review
  → Audit record created automatically by trigger

RIWAYAT PERUBAHAN NILAI - Alice Chen (2106001)
====================================================================================================
Tanggal              Mata Kuliah                    Lama     Baru     Diff   User           
----------------------------------------------------------------------------------------------------
2025-12-14 04:54:06  CS101 (1)                      B/3      A/4      +1.00  dosen_andi     
2025-12-14 04:54:06  CS102 (1)                      C/2      AB/3.5   +1.50  dosen_andi     
```

## 📝 Files

- [grade_audit_schema.sql](grade_audit_schema.sql) - Complete database schema with triggers & views
- [grade_audit_manager.py](grade_audit_manager.py) - Python API for audit management
- `README_GRADE_AUDIT.md` - This documentation

## ✅ Requirements Met

✅ **Tabel `grade_history`** dengan kolom:
- `id`, `grade_id`, `old_value`, `new_value`
- `changed_by`, `changed_at`, `reason`

✅ **Trigger audit otomatis**:
- INSERT trigger for new grades
- UPDATE trigger for grade changes ⭐
- DELETE trigger for removed grades

✅ **View riwayat per mahasiswa**:
- `v_grade_history_mahasiswa` - Main view
- `v_grade_change_summary` - Statistics
- `v_grade_improvements` - Nilai naik/turun
- `v_audit_log_full` - Complete log
- `v_top_editors` - Editor statistics

## 📞 Support

Sistem ini production-ready dengan:
- ✅ Automatic triggers
- ✅ Comprehensive views
- ✅ Python API
- ✅ Demo & documentation
- ✅ Error handling
- ✅ Type safety

---

**Version**: 1.0  
**Last Updated**: December 14, 2025  
**Database Engine**: SQLite 3  
**Python**: 3.8+
