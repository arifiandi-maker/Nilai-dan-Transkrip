-- ================================================================
-- GRADE AUDIT SYSTEM - DATABASE SCHEMA
-- ================================================================
-- Sistem audit untuk tracking perubahan nilai mahasiswa
-- Author: AI Assistant
-- Date: 2025-12-14
-- ================================================================

-- ================================================================
-- TABEL UTAMA: MAHASISWA
-- ================================================================
CREATE TABLE IF NOT EXISTS mahasiswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nim VARCHAR(20) UNIQUE NOT NULL,
    nama VARCHAR(100) NOT NULL,
    program_studi VARCHAR(100) NOT NULL,
    angkatan VARCHAR(4) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- TABEL UTAMA: MATA KULIAH
-- ================================================================
CREATE TABLE IF NOT EXISTS mata_kuliah (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kode_mk VARCHAR(20) UNIQUE NOT NULL,
    nama_mk VARCHAR(200) NOT NULL,
    sks INTEGER NOT NULL CHECK(sks >= 1 AND sks <= 4),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- TABEL UTAMA: GRADES (NILAI MAHASISWA)
-- ================================================================
CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mahasiswa_id INTEGER NOT NULL,
    mata_kuliah_id INTEGER NOT NULL,
    semester INTEGER NOT NULL CHECK(semester >= 1 AND semester <= 14),
    nilai_huruf VARCHAR(2) NOT NULL CHECK(nilai_huruf IN ('A', 'AB', 'B', 'BC', 'C', 'D', 'E')),
    nilai_angka DECIMAL(3,2) NOT NULL CHECK(nilai_angka >= 0.0 AND nilai_angka <= 4.0),
    presensi DECIMAL(5,2) DEFAULT 100.0 CHECK(presensi >= 0.0 AND presensi <= 100.0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100) DEFAULT 'system',
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id) ON DELETE CASCADE,
    FOREIGN KEY (mata_kuliah_id) REFERENCES mata_kuliah(id) ON DELETE CASCADE,
    UNIQUE(mahasiswa_id, mata_kuliah_id, semester)
);

-- ================================================================
-- TABEL AUDIT: GRADE_HISTORY
-- ================================================================
-- Track semua perubahan nilai untuk audit trail dan compliance
CREATE TABLE IF NOT EXISTS grade_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    grade_id INTEGER NOT NULL,
    mahasiswa_id INTEGER NOT NULL,
    mata_kuliah_id INTEGER NOT NULL,
    semester INTEGER NOT NULL,
    
    -- Old values (before update)
    old_nilai_huruf VARCHAR(2),
    old_nilai_angka DECIMAL(3,2),
    
    -- New values (after update)
    new_nilai_huruf VARCHAR(2),
    new_nilai_angka DECIMAL(3,2),
    
    -- Audit information
    changed_by VARCHAR(100) NOT NULL,
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    reason TEXT,
    change_type VARCHAR(20) DEFAULT 'UPDATE' CHECK(change_type IN ('INSERT', 'UPDATE', 'DELETE')),
    
    -- Additional metadata
    ip_address VARCHAR(45),
    user_agent TEXT,
    
    FOREIGN KEY (grade_id) REFERENCES grades(id) ON DELETE CASCADE,
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id) ON DELETE CASCADE,
    FOREIGN KEY (mata_kuliah_id) REFERENCES mata_kuliah(id) ON DELETE CASCADE
);

-- Index untuk performance query riwayat
CREATE INDEX IF NOT EXISTS idx_grade_history_grade_id ON grade_history(grade_id);
CREATE INDEX IF NOT EXISTS idx_grade_history_mahasiswa_id ON grade_history(mahasiswa_id);
CREATE INDEX IF NOT EXISTS idx_grade_history_changed_at ON grade_history(changed_at DESC);
CREATE INDEX IF NOT EXISTS idx_grade_history_changed_by ON grade_history(changed_by);

-- ================================================================
-- TRIGGER: AUTO AUDIT ON INSERT
-- ================================================================
-- Track pembuatan nilai baru
CREATE TRIGGER IF NOT EXISTS trg_grades_insert_audit
AFTER INSERT ON grades
FOR EACH ROW
BEGIN
    INSERT INTO grade_history (
        grade_id,
        mahasiswa_id,
        mata_kuliah_id,
        semester,
        old_nilai_huruf,
        old_nilai_angka,
        new_nilai_huruf,
        new_nilai_angka,
        changed_by,
        changed_at,
        change_type,
        reason
    ) VALUES (
        NEW.id,
        NEW.mahasiswa_id,
        NEW.mata_kuliah_id,
        NEW.semester,
        NULL,  -- no old value for INSERT
        NULL,
        NEW.nilai_huruf,
        NEW.nilai_angka,
        NEW.updated_by,
        CURRENT_TIMESTAMP,
        'INSERT',
        'Initial grade entry'
    );
END;

-- ================================================================
-- TRIGGER: AUTO AUDIT ON UPDATE
-- ================================================================
-- Track setiap perubahan nilai (CORE REQUIREMENT)
CREATE TRIGGER IF NOT EXISTS trg_grades_update_audit
AFTER UPDATE ON grades
FOR EACH ROW
WHEN OLD.nilai_huruf != NEW.nilai_huruf 
   OR OLD.nilai_angka != NEW.nilai_angka
BEGIN
    -- Update timestamp di grades table
    UPDATE grades 
    SET updated_at = CURRENT_TIMESTAMP
    WHERE id = NEW.id;
    
    -- Insert audit record
    INSERT INTO grade_history (
        grade_id,
        mahasiswa_id,
        mata_kuliah_id,
        semester,
        old_nilai_huruf,
        old_nilai_angka,
        new_nilai_huruf,
        new_nilai_angka,
        changed_by,
        changed_at,
        change_type,
        reason
    ) VALUES (
        NEW.id,
        NEW.mahasiswa_id,
        NEW.mata_kuliah_id,
        NEW.semester,
        OLD.nilai_huruf,
        OLD.nilai_angka,
        NEW.nilai_huruf,
        NEW.nilai_angka,
        NEW.updated_by,
        CURRENT_TIMESTAMP,
        'UPDATE',
        'Grade value changed'
    );
END;

-- ================================================================
-- TRIGGER: AUTO AUDIT ON DELETE
-- ================================================================
-- Track penghapusan nilai untuk compliance
CREATE TRIGGER IF NOT EXISTS trg_grades_delete_audit
BEFORE DELETE ON grades
FOR EACH ROW
BEGIN
    INSERT INTO grade_history (
        grade_id,
        mahasiswa_id,
        mata_kuliah_id,
        semester,
        old_nilai_huruf,
        old_nilai_angka,
        new_nilai_huruf,
        new_nilai_angka,
        changed_by,
        changed_at,
        change_type,
        reason
    ) VALUES (
        OLD.id,
        OLD.mahasiswa_id,
        OLD.mata_kuliah_id,
        OLD.semester,
        OLD.nilai_huruf,
        OLD.nilai_angka,
        NULL,
        NULL,
        OLD.updated_by,
        CURRENT_TIMESTAMP,
        'DELETE',
        'Grade record deleted'
    );
END;

-- ================================================================
-- VIEW: RIWAYAT PERUBAHAN PER MAHASISWA
-- ================================================================
CREATE VIEW IF NOT EXISTS v_grade_history_mahasiswa AS
SELECT 
    h.id AS history_id,
    h.changed_at,
    h.change_type,
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode_mk,
    mk.nama_mk,
    mk.sks,
    h.semester,
    h.old_nilai_huruf,
    h.old_nilai_angka,
    h.new_nilai_huruf,
    h.new_nilai_angka,
    -- Calculate difference
    ROUND(CAST(h.new_nilai_angka AS REAL) - CAST(h.old_nilai_angka AS REAL), 2) AS nilai_diff,
    -- Impact on mutu
    ROUND(mk.sks * (CAST(h.new_nilai_angka AS REAL) - COALESCE(CAST(h.old_nilai_angka AS REAL), 0)), 2) AS mutu_diff,
    h.changed_by,
    h.reason,
    h.ip_address
FROM 
    grade_history h
    JOIN mahasiswa m ON h.mahasiswa_id = m.id
    JOIN mata_kuliah mk ON h.mata_kuliah_id = mk.id
ORDER BY 
    m.nim, h.changed_at DESC;

-- ================================================================
-- VIEW: SUMMARY PERUBAHAN PER MAHASISWA
-- ================================================================
CREATE VIEW IF NOT EXISTS v_grade_change_summary AS
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    COUNT(DISTINCT h.grade_id) AS jumlah_nilai_berubah,
    COUNT(CASE WHEN h.change_type = 'INSERT' THEN 1 END) AS jumlah_nilai_baru,
    COUNT(CASE WHEN h.change_type = 'UPDATE' THEN 1 END) AS jumlah_update,
    COUNT(CASE WHEN h.change_type = 'DELETE' THEN 1 END) AS jumlah_delete,
    MIN(h.changed_at) AS perubahan_pertama,
    MAX(h.changed_at) AS perubahan_terakhir,
    COUNT(DISTINCT h.changed_by) AS jumlah_editor
FROM 
    mahasiswa m
    LEFT JOIN grade_history h ON m.id = h.mahasiswa_id
GROUP BY 
    m.id, m.nim, m.nama
ORDER BY 
    jumlah_update DESC;

-- ================================================================
-- VIEW: PERUBAHAN NILAI MENINGKAT/MENURUN
-- ================================================================
CREATE VIEW IF NOT EXISTS v_grade_improvements AS
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode_mk,
    mk.nama_mk,
    h.semester,
    h.old_nilai_huruf || ' (' || h.old_nilai_angka || ')' AS nilai_lama,
    h.new_nilai_huruf || ' (' || h.new_nilai_angka || ')' AS nilai_baru,
    ROUND(CAST(h.new_nilai_angka AS REAL) - CAST(h.old_nilai_angka AS REAL), 2) AS perubahan,
    CASE 
        WHEN CAST(h.new_nilai_angka AS REAL) > CAST(h.old_nilai_angka AS REAL) THEN 'NAIK ↑'
        WHEN CAST(h.new_nilai_angka AS REAL) < CAST(h.old_nilai_angka AS REAL) THEN 'TURUN ↓'
        ELSE 'TETAP ='
    END AS status,
    h.changed_at,
    h.changed_by,
    h.reason
FROM 
    grade_history h
    JOIN mahasiswa m ON h.mahasiswa_id = m.id
    JOIN mata_kuliah mk ON h.mata_kuliah_id = mk.id
WHERE 
    h.change_type = 'UPDATE'
    AND h.old_nilai_angka IS NOT NULL
    AND h.new_nilai_angka IS NOT NULL
ORDER BY 
    ABS(CAST(h.new_nilai_angka AS REAL) - CAST(h.old_nilai_angka AS REAL)) DESC;

-- ================================================================
-- VIEW: AUDIT LOG LENGKAP (CHRONOLOGICAL)
-- ================================================================
CREATE VIEW IF NOT EXISTS v_audit_log_full AS
SELECT 
    h.id,
    h.changed_at AS timestamp,
    h.change_type AS action,
    m.nim,
    m.nama AS mahasiswa,
    mk.kode_mk || ' - ' || mk.nama_mk AS mata_kuliah,
    'Semester ' || h.semester AS semester,
    CASE 
        WHEN h.change_type = 'INSERT' THEN 
            'Nilai baru: ' || h.new_nilai_huruf || ' (' || h.new_nilai_angka || ')'
        WHEN h.change_type = 'UPDATE' THEN 
            'Update: ' || COALESCE(h.old_nilai_huruf, '-') || ' → ' || h.new_nilai_huruf || 
            ' (' || COALESCE(CAST(h.old_nilai_angka AS TEXT), '-') || ' → ' || h.new_nilai_angka || ')'
        WHEN h.change_type = 'DELETE' THEN 
            'Dihapus: ' || h.old_nilai_huruf || ' (' || h.old_nilai_angka || ')'
    END AS detail_perubahan,
    h.changed_by AS user,
    COALESCE(h.reason, '-') AS alasan,
    h.ip_address
FROM 
    grade_history h
    JOIN mahasiswa m ON h.mahasiswa_id = m.id
    JOIN mata_kuliah mk ON h.mata_kuliah_id = mk.id
ORDER BY 
    h.changed_at DESC;

-- ================================================================
-- VIEW: TOP EDITORS (Siapa yang paling sering edit nilai)
-- ================================================================
CREATE VIEW IF NOT EXISTS v_top_editors AS
SELECT 
    changed_by AS editor,
    COUNT(*) AS total_changes,
    COUNT(CASE WHEN change_type = 'INSERT' THEN 1 END) AS inserts,
    COUNT(CASE WHEN change_type = 'UPDATE' THEN 1 END) AS updates,
    COUNT(CASE WHEN change_type = 'DELETE' THEN 1 END) AS deletes,
    COUNT(DISTINCT mahasiswa_id) AS mahasiswa_affected,
    MIN(changed_at) AS first_change,
    MAX(changed_at) AS last_change
FROM 
    grade_history
GROUP BY 
    changed_by
ORDER BY 
    total_changes DESC;

-- ================================================================
-- SAMPLE DATA (Optional - for testing)
-- ================================================================

-- Insert sample mahasiswa
INSERT OR IGNORE INTO mahasiswa (nim, nama, program_studi, angkatan) VALUES
('2106123456', 'Budi Santoso', 'Ilmu Komputer', '2021'),
('2106123457', 'Siti Nurhaliza', 'Sistem Informasi', '2021'),
('2106123458', 'Ahmad Rizki', 'Teknik Informatika', '2021');

-- Insert sample mata kuliah
INSERT OR IGNORE INTO mata_kuliah (kode_mk, nama_mk, sks) VALUES
('CS1001', 'Algoritma dan Pemrograman', 3),
('CS1002', 'Struktur Data', 4),
('CS1003', 'Basis Data', 4),
('CS1004', 'Pemrograman Berorientasi Objek', 3),
('CS1005', 'Sistem Operasi', 3);

-- ================================================================
-- UTILITY QUERIES
-- ================================================================

-- Query 1: Lihat riwayat perubahan nilai mahasiswa tertentu
-- SELECT * FROM v_grade_history_mahasiswa WHERE nim = '2106123456';

-- Query 2: Lihat summary perubahan semua mahasiswa
-- SELECT * FROM v_grade_change_summary;

-- Query 3: Lihat nilai yang naik/turun
-- SELECT * FROM v_grade_improvements WHERE status = 'NAIK ↑';

-- Query 4: Lihat audit log lengkap (latest first)
-- SELECT * FROM v_audit_log_full LIMIT 50;

-- Query 5: Lihat siapa yang paling sering edit nilai
-- SELECT * FROM v_top_editors;

-- Query 6: Lihat perubahan dalam 7 hari terakhir
-- SELECT * FROM v_audit_log_full 
-- WHERE timestamp >= datetime('now', '-7 days')
-- ORDER BY timestamp DESC;

-- Query 7: Lihat mata kuliah yang paling sering diubah nilainya
-- SELECT 
--     mk.kode_mk,
--     mk.nama_mk,
--     COUNT(*) as jumlah_perubahan,
--     COUNT(DISTINCT h.mahasiswa_id) as jumlah_mahasiswa
-- FROM grade_history h
-- JOIN mata_kuliah mk ON h.mata_kuliah_id = mk.id
-- WHERE h.change_type = 'UPDATE'
-- GROUP BY mk.id
-- ORDER BY jumlah_perubahan DESC;

-- ================================================================
-- END OF SCHEMA
-- ================================================================
