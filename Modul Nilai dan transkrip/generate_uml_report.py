import os
import ast
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont


OUTPUT_PDF = "UML_Final_Report.pdf"
DIAGRAM_DIR = "downloads"


def ensure_dirs():
    os.makedirs(DIAGRAM_DIR, exist_ok=True)


def draw_class_box(draw, xy, size, title, attributes=None, methods=None):
    x, y = xy
    w, h = size
    # Outer rectangle
    draw.rectangle([x, y, x + w, y + h], outline=(0, 0, 0), width=2)

    # Title area
    title_h = 36
    draw.line([x, y + title_h, x + w, y + title_h], fill=(0, 0, 0), width=2)
    # Attributes area divider
    attr_h = 70
    draw.line([x, y + title_h + attr_h, x + w, y + title_h + attr_h], fill=(0, 0, 0), width=1)

    # Text
    try:
        font_title = ImageFont.truetype("arial.ttf", 18)
        font_text = ImageFont.truetype("arial.ttf", 14)
    except Exception:
        font_title = ImageFont.load_default()
        font_text = ImageFont.load_default()

    # Center title
    tw, th = draw.textlength(title, font=font_title), 18
    draw.text((x + (w - tw) / 2, y + 8), title, fill=(0, 0, 0), font=font_title)

    # Attributes
    y_attr = y + title_h + 8
    for attr in (attributes or []):
        draw.text((x + 8, y_attr), attr, fill=(0, 0, 0), font=font_text)
        y_attr += 18

    # Methods
    y_m = y + title_h + attr_h + 8
    for m in (methods or []):
        draw.text((x + 8, y_m), m, fill=(0, 0, 0), font=font_text)
        y_m += 18


def draw_arrow(draw, p1, p2, label=None):
    x1, y1 = p1
    x2, y2 = p2
    draw.line([x1, y1, x2, y2], fill=(0, 0, 0), width=2)
    # Simple arrow head
    ah = 8
    angle = 0
    if x2 - x1 != 0:
        angle = (y2 - y1) / (x2 - x1)
    # Draw a triangle at the end pointing roughly towards the direction
    draw.polygon([
        (x2, y2), (x2 - ah, y2 - ah), (x2 - ah, y2 + ah)
    ], outline=(0, 0, 0), fill=None)
    if label:
        try:
            font = ImageFont.truetype("arial.ttf", 14)
        except Exception:
            font = ImageFont.load_default()
        draw.text(((x1 + x2) / 2 + 4, (y1 + y2) / 2 - 12), label, fill=(0, 0, 0), font=font)


def make_class_diagram(path):
    """Create a class diagram image reflecting core components."""
    img = Image.new("RGB", (1400, 900), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Boxes layout
    box_w, box_h = 320, 200

    # GradeAuditManager
    draw_class_box(
        draw, (60, 80), (box_w, box_h), "GradeAuditManager",
        attributes=["db_path: str", "conn: sqlite3.Connection"],
        methods=["tambah_nilai(...)", "tambah_mahasiswa(...)", "get_ips_semester(...)", "_init_database()"]
    )

    # Mahasiswa
    draw_class_box(
        draw, (520, 80), (box_w, box_h), "Mahasiswa",
        attributes=["nim: str", "nama: str", "jurusan: str"],
        methods=["tambah_nilai(...)", "calculate_ipk()", "calculate_ips(semester)"]
    )

    # TranskripGenerator
    draw_class_box(
        draw, (980, 80), (box_w, box_h), "TranskripGenerator",
        attributes=["output_dir: str"],
        methods=["generate_html(mhs)", "predikat(ipk)"]
    )

    # FastAPI App
    draw_class_box(
        draw, (300, 380), (box_w, box_h), "FastAPI App",
        attributes=["templates: Jinja2", "routes: /nilai, /ips"],
        methods=["proses_input_nilai(...)", "ips(nim, semester)"]
    )

    # SQLite DB (external)
    draw_class_box(
        draw, (800, 380), (box_w, box_h), "SQLite DB",
        attributes=["grades", "grade_history", "mahasiswa", "mata_kuliah"],
        methods=["TRIGGERS: audit on insert/update"]
    )

    # Relationships
    # FastAPI uses GradeAuditManager, Mahasiswa
    draw_arrow(draw, (300 + box_w, 480), (520, 180), "uses")
    draw_arrow(draw, (300 + box_w, 520), (60 + box_w, 200), "uses")

    # TranskripGenerator uses Mahasiswa and GradeAuditManager
    draw_arrow(draw, (980, 180), (520 + box_w, 180), "reads")
    draw_arrow(draw, (980, 220), (60 + box_w, 220), "reads")

    # GradeAuditManager persists to SQLite DB
    draw_arrow(draw, (60 + box_w, 260), (800, 420), "persists")

    # Title
    try:
        font_title = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font_title = ImageFont.load_default()
    title = "UML Class Diagram — Sistem Audit Nilai & Transkrip"
    draw.text((20, 20), title, fill=(0, 0, 0), font=font_title)

    img.save(path)


def make_sequence_diagram(path):
    """Create a simple sequence diagram for input nilai with presensi."""
    img = Image.new("RGB", (1400, 900), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 16)
        font_title = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    draw.text((20, 20), "Sequence: Input Nilai (Presensi ≥ 75%)", fill=(0, 0, 0), font=font_title)

    lifelines = [
        ("User", 120),
        ("FastAPI", 420),
        ("GradeAuditManager", 780),
        ("SQLite DB", 1120),
    ]

    # Lifeline headers and vertical lines
    for name, x in lifelines:
        draw.rectangle([x - 80, 60, x + 80, 100], outline=(0, 0, 0), width=2)
        draw.text((x - 70, 70), name, fill=(0, 0, 0), font=font)
        draw.line([x, 100, x, 840], fill=(0, 0, 0), width=1)

    y = 140

    # Messages
    def msg(frm, to, text):
        nonlocal y
        x1 = dict(lifelines)[frm]
        x2 = dict(lifelines)[to]
        draw_arrow(draw, (x1, y), (x2, y), text)
        y += 60

    msg("User", "FastAPI", "POST /nilai/input (nim, mk, presensi)")
    msg("FastAPI", "GradeAuditManager", "tambah_nilai(..., presensi)")
    msg("GradeAuditManager", "GradeAuditManager", "validate presensi ≥ 75%")
    msg("GradeAuditManager", "SQLite DB", "INSERT grades + trigger audit")
    msg("SQLite DB", "GradeAuditManager", "OK")
    msg("GradeAuditManager", "FastAPI", "return success + IPK update")
    msg("FastAPI", "User", "Render hasil input + status")

    img.save(path)


def make_activity_diagram(path):
    """Activity diagram for IPS/IPK calculation logic."""
    img = Image.new("RGB", (1400, 900), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 16)
        font_title = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    draw.text((20, 20), "Activity: Perhitungan IPS & IPK", fill=(0, 0, 0), font=font_title)

    # Nodes (simple rounded rectangles simulated)
    def node(x, y, text):
        draw.rectangle([x, y, x + 300, y + 60], outline=(0, 0, 0), width=2)
        draw.text((x + 10, y + 20), text, fill=(0, 0, 0), font=font)

    def flow(x1, y1, x2, y2, label=None):
        draw_arrow(draw, (x1, y1), (x2, y2), label)

    # Flow for IPS
    node(80, 100, "Mulai (IPS)")
    node(80, 180, "Filter nilai by semester")
    node(80, 260, "Ambil nilai lulus ≥ D")
    node(80, 340, "Terapkan bobot SKS")
    node(80, 420, "Hitung rata-rata tertimbang")
    node(80, 500, "Hasil IPS")

    flow(230, 160, 230, 180, None)
    flow(230, 240, 230, 260, None)
    flow(230, 320, 230, 340, None)
    flow(230, 400, 230, 420, None)
    flow(230, 480, 230, 500, None)

    # Flow for IPK
    node(780, 100, "Mulai (IPK)")
    node(780, 180, "Aggregasi semua semester")
    node(780, 260, "Tangani pengulangan mata kuliah (terbaik)")
    node(780, 340, "Ambil nilai lulus ≥ D")
    node(780, 420, "Hitung rata-rata tertimbang")
    node(780, 500, "Hasil IPK + predikat")

    flow(930, 160, 930, 180, None)
    flow(930, 240, 930, 260, None)
    flow(930, 320, 930, 340, None)
    flow(930, 400, 930, 420, None)
    flow(930, 480, 930, 500, None)

    img.save(path)


def inspect_codebase(paths):
    """Return dict of {file: {class: [methods]}} by parsing AST."""
    result = {}
    for p in paths:
        try:
            with open(p, "r", encoding="utf-8") as f:
                src = f.read()
            tree = ast.parse(src)
        except Exception:
            continue
        classes = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                methods = []
                for b in node.body:
                    if isinstance(b, ast.FunctionDef):
                        methods.append(b.name + "()")
                classes[node.name] = methods
        result[p] = classes
    return result


def add_classes_page(c, classes_info):
    w, h = A4
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "Auto Class Overview")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Dihasilkan dari parsing AST kode sumber")

    y = h - 4.0 * cm
    for file_path, classes in classes_info.items():
        if y < 3 * cm:
            c.showPage()
            c.setFont("Helvetica-Bold", 16)
            c.drawString(2 * cm, h - 2.5 * cm, "Auto Class Overview (lanjut)")
            c.setFont("Helvetica", 10)
            y = h - 3.5 * cm
        c.setFont("Helvetica-Bold", 11)
        c.drawString(2 * cm, y, os.path.basename(file_path))
        y -= 0.6 * cm
        c.setFont("Helvetica", 10)
        if not classes:
            c.drawString(2.5 * cm, y, "(tidak ada class)")
            y -= 0.5 * cm
            continue
        for cls, methods in classes.items():
            c.drawString(2.5 * cm, y, f"Class: {cls}")
            y -= 0.5 * cm
            for m in methods:
                c.drawString(3.0 * cm, y, f"- {m}")
                y -= 0.45 * cm
    c.showPage()


def inspect_imports(paths):
    """Return dict of {file: [imported modules]} using AST."""
    result = {}
    for p in paths:
        imports = []
        try:
            with open(p, "r", encoding="utf-8") as f:
                src = f.read()
            tree = ast.parse(src)
        except Exception:
            result[p] = imports
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for n in node.names:
                    imports.append(n.name)
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                imports.append(mod)
        # Deduplicate & sort
        result[p] = sorted(set(imports))
    return result


def add_imports_page(c, imports_info):
    w, h = A4
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "Associations — Module Imports")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Hubungan ketergantungan antar modul berdasarkan import")

    y = h - 4.0 * cm
    for file_path, imports in imports_info.items():
        if y < 3 * cm:
            c.showPage()
            c.setFont("Helvetica-Bold", 16)
            c.drawString(2 * cm, h - 2.5 * cm, "Associations — Module Imports (lanjut)")
            c.setFont("Helvetica", 10)
            y = h - 3.5 * cm
        c.setFont("Helvetica-Bold", 11)
        c.drawString(2 * cm, y, os.path.basename(file_path))
        y -= 0.6 * cm
        c.setFont("Helvetica", 10)
        if not imports:
            c.drawString(2.5 * cm, y, "(tidak ada import)")
            y -= 0.5 * cm
            continue
        for mod in imports:
            c.drawString(2.5 * cm, y, f"- {mod}")
            y -= 0.45 * cm
    c.showPage()


def make_deployment_diagram(path):
    """Deployment diagram showing runtime components and connections."""
    img = Image.new("RGB", (1400, 900), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 16)
        font_title = ImageFont.truetype("arial.ttf", 22)
    except Exception:
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    draw.text((20, 20), "Deployment: FastAPI ↔ SQLite", fill=(0, 0, 0), font=font_title)

    def node(x, y, w, h, title, lines=None):
        draw.rectangle([x, y, x + w, y + h], outline=(0, 0, 0), width=2)
        draw.text((x + 10, y + 10), title, fill=(0, 0, 0), font=font)
        yy = y + 34
        for ln in (lines or []):
            draw.text((x + 10, yy), ln, fill=(0, 0, 0), font=font)
            yy += 20

    # Nodes
    node(80, 120, 360, 160, "Client (Browser)", ["User submits nilai", "HTTP POST /nilai/input"])
    node(520, 120, 360, 220, "FastAPI (App)", ["Routes: /nilai, /ips", "Templates/Jinja2", "Static/CSS"])
    node(960, 120, 360, 160, "Python Venv", ["Dependencies: reportlab, Pillow, fastapi"])
    node(520, 420, 360, 180, "GradeAuditManager", ["SQLite connection", "Presensi validation", "Migration handling"])
    node(960, 420, 360, 220, "SQLite DB (file)", ["akademik.db", "grades, grade_history", "mahasiswa, mata_kuliah"])

    # Connections
    draw_arrow(draw, (440, 200), (520, 200), "HTTP")  # Browser -> FastAPI
    draw_arrow(draw, (880, 200), (960, 200), "exec env")  # FastAPI -> Venv
    draw_arrow(draw, (700, 340), (700, 420), "calls")  # FastAPI -> Manager
    draw_arrow(draw, (880, 510), (960, 510), "SQL")  # Manager -> SQLite
    draw_arrow(draw, (520, 220), (440, 220), "HTML resp")  # FastAPI -> Browser

    img.save(path)


def build_pdf(pdf_path, class_img, seq_img, act_img, dep_img, classes_info, imports_info):
    c = canvas.Canvas(pdf_path, pagesize=A4)
    w, h = A4

    # Cover
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(2 * cm, h - 3 * cm, "Laporan Final — UML Diagram")
    c.setFont("Helvetica", 12)
    c.drawString(2 * cm, h - 4.2 * cm, "Sistem Audit Nilai, IPS/IPK & Transkrip (FastAPI + SQLite)")
    c.drawString(2 * cm, h - 5.0 * cm, f"Tanggal: {datetime.now().strftime('%Y-%m-%d')}")
    c.drawString(2 * cm, h - 5.8 * cm, "Komponen: GradeAuditManager, Mahasiswa, TranskripGenerator, FastAPI, SQLite DB")
    c.showPage()

    # Class Diagram page
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "UML Class Diagram")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Relasi penggunaan antara komponen utama dan penyimpanan data")
    c.drawImage(class_img, 1 * cm, 3 * cm, width=w - 2 * cm, height=h - 7 * cm, preserveAspectRatio=True, anchor='c')
    c.showPage()

    # Sequence Diagram page
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "Sequence Diagram — Input Nilai")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Alur request dari User hingga penyimpanan ke DB dengan audit")
    c.drawImage(seq_img, 1 * cm, 3 * cm, width=w - 2 * cm, height=h - 7 * cm, preserveAspectRatio=True, anchor='c')
    c.showPage()

    # Activity Diagram page
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "Activity Diagram — IPS & IPK")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Langkah-langkah perhitungan rata-rata tertimbang dan predikat")
    c.drawImage(act_img, 1 * cm, 3 * cm, width=w - 2 * cm, height=h - 7 * cm, preserveAspectRatio=True, anchor='c')
    c.showPage()

    # Auto Class Overview pages
    add_classes_page(c, classes_info)

    # Deployment Diagram page
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, h - 2.5 * cm, "Deployment Diagram — Runtime")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 3.2 * cm, "Komponen runtime: Client, FastAPI, Venv, Manager, SQLite DB")
    c.drawImage(dep_img, 1 * cm, 3 * cm, width=w - 2 * cm, height=h - 7 * cm, preserveAspectRatio=True, anchor='c')
    c.showPage()

    # Associations / Imports Overview pages
    add_imports_page(c, imports_info)

    c.save()


def main():
    ensure_dirs()
    class_path = os.path.join(DIAGRAM_DIR, "uml_class_diagram.png")
    seq_path = os.path.join(DIAGRAM_DIR, "uml_sequence_diagram.png")
    act_path = os.path.join(DIAGRAM_DIR, "uml_activity_ips_ipk.png")
    dep_path = os.path.join(DIAGRAM_DIR, "uml_deployment_diagram.png")
    pdf_path = OUTPUT_PDF

    make_class_diagram(class_path)
    make_sequence_diagram(seq_path)
    make_activity_diagram(act_path)
    make_deployment_diagram(dep_path)
    classes_info = inspect_codebase([
        "grade_audit_manager.py",
        "mahasiswa.py",
        "transkrip_generator.py",
        "app.py",
    ])
    imports_info = inspect_imports([
        "grade_audit_manager.py",
        "mahasiswa.py",
        "transkrip_generator.py",
        "app.py",
    ])
    build_pdf(pdf_path, class_path, seq_path, act_path, dep_path, classes_info, imports_info)
    print(f"✓ Generated {pdf_path}")


if __name__ == "__main__":
    main()
