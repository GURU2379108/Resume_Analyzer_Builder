"""
Append 6 new slides (9-14) to the existing Premium PPT.
Adds: Flowchart, ERD, DFD L0, DFD L1, DFD L2, References.
Also adds XML-level slide transition effects to ALL 14 slides.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import os, glob

# ──────────────────────────────────────────────
# Config
# ──────────────────────────────────────────────
IMG_DIR = r"C:\Users\hp\.gemini\antigravity\brain\a26d5619-c912-427e-a219-b5d2b986d572"
INPUT_PPT = r"C:\Users\hp\Desktop\AI\Resume_Analyzer_Builder\AI_Resume_Analyzer_Premium_Presentation.pptx"
OUTPUT_PPT = r"C:\Users\hp\Desktop\AI\Resume_Analyzer_Builder\AI_Resume_Analyzer_Full_14_Slides.pptx"

def find_img(prefix):
    pattern = os.path.join(IMG_DIR, f"{prefix}*.png")
    matches = glob.glob(pattern)
    return matches[0] if matches else None

IMAGES = {
    9: find_img("slide9_flowchart"),
    10: find_img("slide10_erd"),
    11: find_img("slide11_dfd0"),
    12: find_img("slide12_dfd1"),
    13: find_img("slide13_dfd2"),
    14: find_img("slide14_references"),
}

# Colors
GOLD = RGBColor(0xD4, 0xAF, 0x37)
BRIGHT_GOLD = RGBColor(0xFF, 0xD7, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
DARK_BG = RGBColor(0x0A, 0x0E, 0x1A)
NEON_BLUE = RGBColor(0x00, 0x9E, 0xFF)
SOFT_BLUE = RGBColor(0x5B, 0x9B, 0xD5)

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

prs = Presentation(INPUT_PPT)

# ──────────────────────────────────────────────
# Helpers (same as original)
# ──────────────────────────────────────────────
def add_bg_image(slide, img_path):
    if img_path and os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Emu(0), Emu(0), SLIDE_WIDTH, SLIDE_HEIGHT)

def add_dark_overlay(slide):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(0), Emu(0), SLIDE_WIDTH, SLIDE_HEIGHT)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0x08, 0x0C, 0x18)
    shape.line.fill.background()

def add_frosted_panel(slide, left, top, width, height, border_color=GOLD):
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    panel.fill.solid()
    panel.fill.fore_color.rgb = RGBColor(0x12, 0x1A, 0x2E)
    panel.line.color.rgb = border_color
    panel.line.width = Pt(1.5)
    return panel

def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_multiline_text(slide, left, top, width, height, lines, font_size=12,
                       color=LIGHT_GRAY, bold=False, font_name="Calibri", line_spacing=Pt(6)):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.name = font_name
        p.space_after = line_spacing
    return txBox

def add_accent_line(slide, left, top, width, color=GOLD):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(2))
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()

def add_flow_box(slide, left, top, width, height, text, border_color=GOLD, text_color=WHITE, font_size=11):
    """Add a flowchart-style box."""
    panel = add_frosted_panel(slide, left, top, width, height, border_color)
    add_text_box(slide, left + Inches(0.1), top + Inches(0.05), width - Inches(0.2), height - Inches(0.1),
                 text, font_size=font_size, color=text_color, bold=True, alignment=PP_ALIGN.CENTER)
    return panel

def add_arrow_down(slide, center_x, top, length=Inches(0.3), color=NEON_BLUE):
    add_text_box(slide, center_x - Inches(0.15), top, Inches(0.3), length,
                 "|", font_size=14, color=color, bold=True, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════
# SLIDE 9: SYSTEM FLOWCHART
# ═══════════════════════════════════════════════
s9 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s9, IMAGES[9])
add_dark_overlay(s9)

add_text_box(s9, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "SYSTEM FLOWCHART", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")
add_text_box(s9, Inches(0.8), Inches(0.85), Inches(11.7), Inches(0.35),
             "Operational Pipeline  --  User Journey vs Admin Operations",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# --- LEFT: User Journey ---
left_x = Inches(0.8)
col_w = Inches(5.5)
box_w = Inches(4.0)
box_h = Inches(0.5)
start_y = Inches(1.5)

add_text_box(s9, left_x + Inches(0.7), start_y, Inches(4), Inches(0.4),
             "USER JOURNEY", font_size=16, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)

user_steps = [
    ("Register / Login", GOLD),
    ("Role Check: user", NEON_BLUE),
    ("Upload Resume (PDF/DOCX)", GOLD),
    ("Text Extraction (PyPDF2)", GOLD),
    ("AI Analysis (Gemini 2.5 Flash)", BRIGHT_GOLD),
    ("View Results (Score + Skills)", GOLD),
    ("Resume Builder  -->  PDF Export", GOLD),
    ("My Dashboard (History)", NEON_BLUE),
]

box_center = left_x + Inches(0.75)
for i, (label, bcolor) in enumerate(user_steps):
    y = start_y + Inches(0.5) + i * Inches(0.7)
    add_flow_box(s9, box_center, y, box_w, box_h, label, border_color=bcolor, font_size=11)
    if i < len(user_steps) - 1:
        add_text_box(s9, box_center + box_w / 2 - Inches(0.15), y + box_h, Inches(0.3), Inches(0.22),
                     "v", font_size=11, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)

# --- RIGHT: Admin Operations ---
right_x = Inches(7.0)
add_text_box(s9, right_x + Inches(0.7), start_y, Inches(4), Inches(0.4),
             "ADMIN OPERATIONS", font_size=16, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)

admin_steps = [
    ("Login (admin@gmail.com)", GOLD),
    ("Role Check: admin", BRIGHT_GOLD),
    ("View System Metrics", GOLD),
    ("Top 10 Skills Bar Chart", GOLD),
    ("ATS Score Pie Chart", GOLD),
    ("Upload Trends Line Chart", GOLD),
    ("Browse All User Resumes", GOLD),
    ("Download 5 PDF Reports", BRIGHT_GOLD),
]

admin_center = right_x + Inches(0.75)
for i, (label, bcolor) in enumerate(admin_steps):
    y = start_y + Inches(0.5) + i * Inches(0.7)
    add_flow_box(s9, admin_center, y, box_w, box_h, label, border_color=bcolor, font_size=11)
    if i < len(admin_steps) - 1:
        add_text_box(s9, admin_center + box_w / 2 - Inches(0.15), y + box_h, Inches(0.3), Inches(0.22),
                     "v", font_size=11, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)

# Center divider label
add_text_box(s9, Inches(5.8), Inches(3.5), Inches(1.7), Inches(0.5),
             "RBAC\nSPLIT", font_size=12, color=GOLD, bold=True, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════
# SLIDE 10: ERD
# ═══════════════════════════════════════════════
s10 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s10, IMAGES[10])
add_dark_overlay(s10)

add_text_box(s10, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "ENTITY-RELATIONSHIP DIAGRAM", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")
add_text_box(s10, Inches(0.8), Inches(0.85), Inches(11.7), Inches(0.35),
             "Relational Database Schema  --  SQLite 3.x", font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# 4 Entity panels in a horizontal row
entities = [
    ("USERS", ["id  INTEGER  [PK]", "name  TEXT", "email  TEXT  [UNIQUE]", "password  TEXT", "role  TEXT"]),
    ("RESUMES", ["id  INTEGER  [PK]", "user_id  INT  [FK]", "file_name  TEXT", "upload_date  DATETIME", "extracted_text  TEXT"]),
    ("ANALYSIS", ["id  INTEGER  [PK]", "resume_id  INT  [FK]", "ats_score  INTEGER", "summary  TEXT", "skills  TEXT (JSON)", "missing_skills  TEXT", "suggestions  TEXT"]),
    ("REPORTS", ["id  INTEGER  [PK]", "resume_id  INT  [FK]", "report_type  TEXT", "content  TEXT", "created_at  DATETIME"]),
]

ent_w = Inches(2.8)
ent_h = Inches(3.5)
ent_top = Inches(1.5)
ent_gap = Inches(0.25)
ent_start = Inches(0.55)

for i, (ename, ecols) in enumerate(entities):
    left = ent_start + i * (ent_w + ent_gap)
    add_frosted_panel(s10, left, ent_top, ent_w, ent_h, GOLD)
    add_text_box(s10, left + Inches(0.15), ent_top + Inches(0.1), ent_w - Inches(0.3), Inches(0.35),
                 ename, font_size=15, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
    add_accent_line(s10, left + Inches(0.15), ent_top + Inches(0.45), ent_w - Inches(0.3), GOLD)
    add_multiline_text(s10, left + Inches(0.15), ent_top + Inches(0.55), ent_w - Inches(0.3), Inches(2.8),
                       ecols, font_size=10, color=LIGHT_GRAY, font_name="Consolas")

# Relationship arrows row
rel_y = Inches(5.3)
add_text_box(s10, Inches(0.55), rel_y, Inches(12.2), Inches(0.4),
             "USERS  --[ 1 : N ]-->  RESUMES  --[ 1 : 1 ]-->  ANALYSIS          RESUMES  --[ 1 : N ]-->  REPORTS",
             font_size=14, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER, font_name="Consolas")

# Cardinality explanation
add_frosted_panel(s10, Inches(2.5), Inches(5.9), Inches(8.3), Inches(1.0), NEON_BLUE)
add_multiline_text(s10, Inches(2.7), Inches(6.0), Inches(7.9), Inches(0.9),
                   ["1:N  --  One User uploads Many Resumes  |  One Resume generates Many Reports",
                    "1:1  --  Each Resume has exactly One Analysis record",
                    "FK Integrity enforced via FOREIGN KEY constraints  |  JSON-in-TEXT for flexible skill storage"],
                   font_size=10, color=LIGHT_GRAY)


# ═══════════════════════════════════════════════
# SLIDE 11: DFD LEVEL 0
# ═══════════════════════════════════════════════
s11 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s11, IMAGES[11])
add_dark_overlay(s11)

add_text_box(s11, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "DFD LEVEL 0  --  CONTEXT DIAGRAM", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# Center system bubble
cx, cy = Inches(4.3), Inches(2.5)
sys_w, sys_h = Inches(4.7), Inches(2.5)
add_frosted_panel(s11, cx, cy, sys_w, sys_h, BRIGHT_GOLD)
add_text_box(s11, cx + Inches(0.3), cy + Inches(0.4), sys_w - Inches(0.6), Inches(0.5),
             "AI RESUME ANALYZER", font_size=20, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, cx + Inches(0.3), cy + Inches(0.9), sys_w - Inches(0.6), Inches(0.5),
             "SYSTEM", font_size=20, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, cx + Inches(0.3), cy + Inches(1.5), sys_w - Inches(0.6), Inches(0.5),
             "Python + Streamlit + SQLite", font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Left entity: USER
add_frosted_panel(s11, Inches(0.5), Inches(2.0), Inches(2.5), Inches(1.2), NEON_BLUE)
add_text_box(s11, Inches(0.6), Inches(2.1), Inches(2.3), Inches(0.4),
             "USER", font_size=16, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(0.6), Inches(2.5), Inches(2.3), Inches(0.5),
             "Uploads Resume\nViews Analysis & Builds CV", font_size=10, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Left entity: ADMIN
add_frosted_panel(s11, Inches(0.5), Inches(4.5), Inches(2.5), Inches(1.2), NEON_BLUE)
add_text_box(s11, Inches(0.6), Inches(4.6), Inches(2.3), Inches(0.4),
             "ADMIN", font_size=16, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(0.6), Inches(5.0), Inches(2.3), Inches(0.5),
             "Views Analytics\nDownloads 5 PDF Reports", font_size=10, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Right entity: GEMINI API
add_frosted_panel(s11, Inches(10.3), Inches(3.0), Inches(2.5), Inches(1.5), BRIGHT_GOLD)
add_text_box(s11, Inches(10.4), Inches(3.1), Inches(2.3), Inches(0.4),
             "GEMINI API", font_size=16, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(10.4), Inches(3.5), Inches(2.3), Inches(0.7),
             "Google Gemini 2.5 Flash\nReceives Prompt\nReturns JSON Analysis", font_size=10, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Arrows with labels
add_text_box(s11, Inches(3.0), Inches(1.8), Inches(1.5), Inches(0.3),
             "Resume & Creds -->", font_size=9, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(3.0), Inches(3.6), Inches(1.5), Inches(0.3),
             "<-- Dashboard", font_size=9, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(3.0), Inches(4.8), Inches(1.5), Inches(0.3),
             "Credentials -->", font_size=9, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(3.0), Inches(5.5), Inches(1.5), Inches(0.3),
             "<-- Reports & Charts", font_size=9, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(9.0), Inches(2.8), Inches(1.5), Inches(0.3),
             "Prompt -->", font_size=9, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s11, Inches(9.0), Inches(4.5), Inches(1.5), Inches(0.3),
             "<-- JSON", font_size=9, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════
# SLIDE 12: DFD LEVEL 1
# ═══════════════════════════════════════════════
s12 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s12, IMAGES[12])
add_dark_overlay(s12)

add_text_box(s12, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "DFD LEVEL 1  --  PROCESS DECOMPOSITION", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# Top row: 6 Processes
processes = [
    ("1.0", "Auth &\nRole Check"),
    ("2.0", "Upload &\nParse"),
    ("3.0", "AI\nAnalysis"),
    ("4.0", "User\nDashboard"),
    ("5.0", "Admin\nAnalytics"),
    ("6.0", "Report\nGenerator"),
]

proc_w = Inches(1.8)
proc_h = Inches(1.3)
proc_top = Inches(1.3)
proc_gap = Inches(0.15)
proc_start = Inches(0.5)

for i, (pid, plabel) in enumerate(processes):
    left = proc_start + i * (proc_w + proc_gap)
    add_frosted_panel(s12, left, proc_top, proc_w, proc_h, NEON_BLUE)
    add_text_box(s12, left + Inches(0.05), proc_top + Inches(0.05), proc_w - Inches(0.1), Inches(0.3),
                 pid, font_size=14, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(s12, left + Inches(0.05), proc_top + Inches(0.35), proc_w - Inches(0.1), Inches(0.8),
                 plabel, font_size=11, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# Flow arrows
add_text_box(s12, Inches(0.5), Inches(2.7), Inches(12), Inches(0.3),
             "-->          -->          -->          -->          -->",
             font_size=16, color=GOLD, bold=True, alignment=PP_ALIGN.CENTER, font_name="Consolas")

# Bottom row: 4 Data Stores
stores = [
    ("D1", "Users DB", "id, name, email,\npassword, role"),
    ("D2", "Resumes DB", "id, user_id, file_name,\nupload_date, text"),
    ("D3", "Analysis DB", "id, resume_id, ats_score,\nskills, suggestions"),
    ("D4", "Reports DB", "id, resume_id,\nreport_type, content"),
]

store_w = Inches(2.7)
store_h = Inches(1.6)
store_top = Inches(3.3)
store_gap = Inches(0.3)
store_start = Inches(0.65)

for i, (sid, sname, scols) in enumerate(stores):
    left = store_start + i * (store_w + store_gap)
    add_frosted_panel(s12, left, store_top, store_w, store_h, GOLD)
    add_text_box(s12, left + Inches(0.1), store_top + Inches(0.08), store_w - Inches(0.2), Inches(0.3),
                 f"{sid}: {sname}", font_size=13, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
    add_accent_line(s12, left + Inches(0.1), store_top + Inches(0.4), store_w - Inches(0.2), GOLD)
    add_text_box(s12, left + Inches(0.1), store_top + Inches(0.5), store_w - Inches(0.2), Inches(1.0),
                 scols, font_size=10, color=LIGHT_GRAY, font_name="Consolas", alignment=PP_ALIGN.CENTER)

# Connection labels
add_text_box(s12, Inches(0.5), Inches(5.2), Inches(12.3), Inches(0.3),
             "Process 1.0 --> D1  |  Process 2.0 --> D2  |  Process 3.0 --> D3  |  Process 6.0 --> D4",
             font_size=10, color=NEON_BLUE, alignment=PP_ALIGN.CENTER, font_name="Consolas")

# External entities
add_frosted_panel(s12, Inches(0.5), Inches(5.7), Inches(3.5), Inches(1.2), NEON_BLUE)
add_text_box(s12, Inches(0.6), Inches(5.8), Inches(3.3), Inches(0.3),
             "EXTERNAL ENTITIES", font_size=12, color=NEON_BLUE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s12, Inches(0.6), Inches(6.15), Inches(3.3), Inches(0.6),
             "User (Job Seeker)  -->  Proc 1.0, 2.0, 4.0\nAdmin  -->  Proc 1.0, 5.0, 6.0\nGemini API  <-->  Proc 3.0",
             font_size=10, color=LIGHT_GRAY, font_name="Consolas")

add_frosted_panel(s12, Inches(4.5), Inches(5.7), Inches(8.3), Inches(1.2), GOLD)
add_text_box(s12, Inches(4.6), Inches(5.8), Inches(8.1), Inches(0.3),
             "DATA FLOW SUMMARY", font_size=12, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(s12, Inches(4.6), Inches(6.15), Inches(8.1), Inches(0.6),
             "User uploads resume --> Proc 2.0 extracts text --> Proc 3.0 sends to Gemini API --> JSON stored in D3\n"
             "Admin queries D1+D2+D3 via Proc 5.0 --> Charts rendered | Proc 6.0 fetches D3 --> Generates 5 PDF reports",
             font_size=10, color=LIGHT_GRAY)


# ═══════════════════════════════════════════════
# SLIDE 13: DFD LEVEL 2
# ═══════════════════════════════════════════════
s13 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s13, IMAGES[13])
add_dark_overlay(s13)

add_text_box(s13, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "DFD LEVEL 2  --  SUB-PROCESS DECOMPOSITION", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# TOP ROW: Process 3.0 AI Analysis
add_frosted_panel(s13, Inches(0.5), Inches(1.2), Inches(12.3), Inches(2.6), NEON_BLUE)
add_text_box(s13, Inches(0.7), Inches(1.3), Inches(5), Inches(0.35),
             "PROCESS 3.0 :  AI ANALYSIS PIPELINE", font_size=15, color=NEON_BLUE, bold=True)
add_accent_line(s13, Inches(0.7), Inches(1.7), Inches(11.9), NEON_BLUE)

sub3 = [
    ("3.1", "Receive\nExtracted Text"),
    ("3.2", "Construct\nPrompt"),
    ("3.3", "Call Gemini\n2.5 Flash API"),
    ("3.4", "Strip Markdown\nFences"),
    ("3.5", "Parse JSON\nResponse"),
    ("3.6", "Store in\nAnalysis DB"),
]

sub_w = Inches(1.7)
sub_h = Inches(1.0)
sub_top = Inches(2.0)
sub_start = Inches(0.7)

for i, (sid, slabel) in enumerate(sub3):
    left = sub_start + i * (sub_w + Inches(0.15))
    add_frosted_panel(s13, left, sub_top, sub_w, sub_h, GOLD)
    add_text_box(s13, left + Inches(0.05), sub_top + Inches(0.05), sub_w - Inches(0.1), Inches(0.25),
                 sid, font_size=11, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(s13, left + Inches(0.05), sub_top + Inches(0.3), sub_w - Inches(0.1), Inches(0.6),
                 slabel, font_size=10, color=WHITE, alignment=PP_ALIGN.CENTER)

# Arrows between sub-processes
for i in range(5):
    ax = sub_start + (i + 1) * sub_w + i * Inches(0.15)
    add_text_box(s13, ax, sub_top + Inches(0.3), Inches(0.15), Inches(0.3),
                 ">", font_size=14, color=GOLD, bold=True)

# BOTTOM ROW: Process 5.0 Admin Analytics
add_frosted_panel(s13, Inches(0.5), Inches(4.2), Inches(12.3), Inches(2.8), BRIGHT_GOLD)
add_text_box(s13, Inches(0.7), Inches(4.3), Inches(5), Inches(0.35),
             "PROCESS 5.0 :  ADMIN ANALYTICS & REPORTS", font_size=15, color=BRIGHT_GOLD, bold=True)
add_accent_line(s13, Inches(0.7), Inches(4.7), Inches(11.9), BRIGHT_GOLD)

sub5 = [
    ("5.1", "Aggregate\nUser Count"),
    ("5.2", "Count Resumes\n& Trends"),
    ("5.3", "Avg ATS Score\n& Extract Skills"),
    ("5.4", "Render Charts\n(Matplotlib)"),
    ("5.5", "Fetch Analysis\nfor Resume"),
    ("5.6", "Generate 5\nPDF Reports"),
]

sub5_top = Inches(5.0)
for i, (sid, slabel) in enumerate(sub5):
    left = sub_start + i * (sub_w + Inches(0.15))
    add_frosted_panel(s13, left, sub5_top, sub_w, sub_h, GOLD)
    add_text_box(s13, left + Inches(0.05), sub5_top + Inches(0.05), sub_w - Inches(0.1), Inches(0.25),
                 sid, font_size=11, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(s13, left + Inches(0.05), sub5_top + Inches(0.3), sub_w - Inches(0.1), Inches(0.6),
                 slabel, font_size=10, color=WHITE, alignment=PP_ALIGN.CENTER)

for i in range(5):
    ax = sub_start + (i + 1) * sub_w + i * Inches(0.15)
    add_text_box(s13, ax, sub5_top + Inches(0.3), Inches(0.15), Inches(0.3),
                 ">", font_size=14, color=GOLD, bold=True)


# ═══════════════════════════════════════════════
# SLIDE 14: REFERENCES
# ═══════════════════════════════════════════════
s14 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(s14, IMAGES[14])
add_dark_overlay(s14)

add_text_box(s14, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.6),
             "REFERENCES & TECHNOLOGY STACK", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# Left column: Core Documentation
left_col = Inches(0.8)
col_w = Inches(5.5)
ref_top = Inches(1.3)

add_frosted_panel(s14, left_col, ref_top, col_w, Inches(5.5), NEON_BLUE)
add_text_box(s14, left_col + Inches(0.2), ref_top + Inches(0.15), col_w - Inches(0.4), Inches(0.35),
             "CORE DOCUMENTATION", font_size=15, color=NEON_BLUE, bold=True)
add_accent_line(s14, left_col + Inches(0.2), ref_top + Inches(0.5), Inches(3), NEON_BLUE)

core_refs = [
    "Streamlit Documentation",
    "  docs.streamlit.io",
    "",
    "Google Gemini API Docs",
    "  ai.google.dev/docs",
    "",
    "Python 3.10+ Official Docs",
    "  docs.python.org/3/",
    "",
    "PyPDF2 Documentation",
    "  pypdf2.readthedocs.io",
    "",
    "pdfplumber Documentation",
    "  github.com/jsvine/pdfplumber",
    "",
    "python-docx Documentation",
    "  python-docx.readthedocs.io",
]

for i, line in enumerate(core_refs):
    is_url = line.startswith("  ")
    y = ref_top + Inches(0.6) + i * Inches(0.27)
    color = GOLD if is_url else WHITE
    bold = not is_url
    fs = 10 if is_url else 12
    add_text_box(s14, left_col + Inches(0.3), y, col_w - Inches(0.6), Inches(0.25),
                 line, font_size=fs, color=color, bold=bold)

# Right column: Academic Frameworks
right_col = Inches(7.0)
add_frosted_panel(s14, right_col, ref_top, col_w, Inches(5.5), BRIGHT_GOLD)
add_text_box(s14, right_col + Inches(0.2), ref_top + Inches(0.15), col_w - Inches(0.4), Inches(0.35),
             "ACADEMIC FRAMEWORKS", font_size=15, color=BRIGHT_GOLD, bold=True)
add_accent_line(s14, right_col + Inches(0.2), ref_top + Inches(0.5), Inches(3), BRIGHT_GOLD)

acad_refs = [
    "SQLite Documentation",
    "  sqlite.org/docs.html",
    "",
    "ReportLab User Guide",
    "  reportlab.com/docs/",
    "",
    "Matplotlib Documentation",
    "  matplotlib.org/stable/",
    "",
    "Pandas Documentation",
    "  pandas.pydata.org/docs/",
    "",
    "Cappelli, P. (2019)",
    "  Harvard Business Review",
    "",
    "OWASP Password Storage",
    "  cheatsheetseries.owasp.org",
]

for i, line in enumerate(acad_refs):
    is_url = line.startswith("  ")
    y = ref_top + Inches(0.6) + i * Inches(0.27)
    color = GOLD if is_url else WHITE
    bold = not is_url
    fs = 10 if is_url else 12
    add_text_box(s14, right_col + Inches(0.3), y, col_w - Inches(0.6), Inches(0.25),
                 line, font_size=fs, color=color, bold=bold)


# ═══════════════════════════════════════════════
# ADD TRANSITIONS TO ALL 14 SLIDES (via XML)
# ═══════════════════════════════════════════════
# PowerPoint transition types via Open XML
nsmap = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'p14': 'http://schemas.microsoft.com/office/powerpoint/2010/main',
}

# Transition configurations per slide
# Format: (transition_element_name, duration_ms, advance_after_ms)
transitions = {
    0: ("fade", 1500, None),       # Slide 1: Fade
    1: ("push", 1000, None),       # Slide 2: Push
    2: ("fade", 1200, None),       # Slide 3: Fade
    3: ("wipe", 1000, None),       # Slide 4: Wipe
    4: ("push", 1000, None),       # Slide 5: Push
    5: ("fade", 1200, None),       # Slide 6: Fade (dissolve)
    6: ("wipe", 1000, None),       # Slide 7: Wipe
    7: ("fade", 1500, None),       # Slide 8: Fade
    8: ("push", 1200, None),       # Slide 9: Smooth slide-in (push)
    9: ("fade", 1500, None),       # Slide 10: Dissolve/Fade
    10: ("fade", 1000, None),      # Slide 11: Fade (motion blur sim)
    11: ("push", 1200, None),      # Slide 12: Push (split-screen sim)
    12: ("wipe", 1000, None),      # Slide 13: Wipe right
    13: ("push", 1200, None),      # Slide 14: Push up
}

for idx, slide in enumerate(prs.slides):
    if idx not in transitions:
        continue
    trans_type, dur_ms, adv_ms = transitions[idx]

    # Remove existing transition if any
    slide_elem = slide._element
    existing = slide_elem.findall('{http://schemas.openxmlformats.org/presentationml/2006/main}transition')
    for e in existing:
        slide_elem.remove(e)

    # Build transition XML
    trans_elem = etree.SubElement(slide_elem,
        '{http://schemas.openxmlformats.org/presentationml/2006/main}transition')
    trans_elem.set('spd', 'med')

    if trans_type == "fade":
        child = etree.SubElement(trans_elem,
            '{http://schemas.openxmlformats.org/presentationml/2006/main}fade')
        child.set('thruBlk', '0')
    elif trans_type == "push":
        child = etree.SubElement(trans_elem,
            '{http://schemas.openxmlformats.org/presentationml/2006/main}push')
        child.set('dir', 'l')
    elif trans_type == "wipe":
        child = etree.SubElement(trans_elem,
            '{http://schemas.openxmlformats.org/presentationml/2006/main}wipe')
        child.set('dir', 'r')


# ──────────────────────────────────────────────
# SAVE
# ──────────────────────────────────────────────
prs.save(OUTPUT_PPT)
print(f"Premium PPT saved: {OUTPUT_PPT}")
print(f"Total slides: {len(prs.slides)}")
print(f"New images used: {sum(1 for v in IMAGES.values() if v)}")
print("Transitions applied to all 14 slides.")
