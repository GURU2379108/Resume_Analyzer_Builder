"""
Premium PPT Generator: AI Resume Analyzer and Builder
Builds an 8-slide professional presentation with AI-generated backgrounds.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os
import glob

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────
IMG_DIR = r"C:\Users\hp\.gemini\antigravity\brain\a26d5619-c912-427e-a219-b5d2b986d572"
OUTPUT_PATH = r"C:\Users\hp\Desktop\AI\Resume_Analyzer_Builder\AI_Resume_Analyzer_Premium_Presentation.pptx"

# Find images by prefix
def find_img(prefix):
    pattern = os.path.join(IMG_DIR, f"{prefix}*.png")
    matches = glob.glob(pattern)
    return matches[0] if matches else None

IMAGES = {
    1: find_img("slide1_title_gateway"),
    2: find_img("slide2_architecture_flow"),
    3: find_img("slide3_analytics_data"),
    4: find_img("slide4_optimization"),
    5: find_img("slide5_clockwork_pipeline"),
    6: find_img("slide6_database_crystal"),
    7: find_img("slide7_growth_metaphor"),
    8: find_img("slide8_reflective_pool"),
}

# Colors
GOLD = RGBColor(0xD4, 0xAF, 0x37)
BRIGHT_GOLD = RGBColor(0xFF, 0xD7, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
DARK_BG = RGBColor(0x0A, 0x0E, 0x1A)
PANEL_BG = RGBColor(0x14, 0x1E, 0x30)
SOFT_RED = RGBColor(0xE8, 0x4C, 0x4C)
SOFT_GREEN = RGBColor(0x4C, 0xE8, 0x7C)
NEON_BLUE = RGBColor(0x00, 0x9E, 0xFF)

# Presentation dimensions (16:9)
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT


# ──────────────────────────────────────────────
# Helper Functions
# ──────────────────────────────────────────────

def add_bg_image(slide, img_path):
    """Add a full-slide background image."""
    if img_path and os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Emu(0), Emu(0), SLIDE_WIDTH, SLIDE_HEIGHT)

def add_dark_overlay(slide, alpha=0.55):
    """Add a semi-transparent dark overlay for text readability."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(0), Emu(0), SLIDE_WIDTH, SLIDE_HEIGHT)
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BG
    shape.fill.fore_color.brightness = 0
    shape.line.fill.background()
    # We can't set true alpha in python-pptx, so we use a darker shade
    shape.fill.fore_color.rgb = RGBColor(0x08, 0x0C, 0x18)

def add_frosted_panel(slide, left, top, width, height, border_color=GOLD):
    """Add a frosted glass panel effect."""
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    panel.fill.solid()
    panel.fill.fore_color.rgb = RGBColor(0x12, 0x1A, 0x2E)
    panel.line.color.rgb = border_color
    panel.line.width = Pt(1.5)
    panel.rotation = 0
    return panel

def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    """Add a text box with specified formatting."""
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

def add_bullet_list(slide, left, top, width, height, items, font_size=14,
                    color=LIGHT_GRAY, bullet_char="▸", font_name="Calibri"):
    """Add a bulleted list."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"{bullet_char}  {item}"
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = font_name
        p.space_after = Pt(8)
    return txBox

def add_accent_line(slide, left, top, width, color=GOLD):
    """Add a thin decorative accent line."""
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(2))
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()
    return line


# ═══════════════════════════════════════════════
# SLIDE 1: TITLE SLIDE
# ═══════════════════════════════════════════════

slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
add_bg_image(slide1, IMAGES[1])
add_dark_overlay(slide1)

# Title
add_text_box(slide1, Inches(1.5), Inches(1.8), Inches(10.3), Inches(1.5),
             "AI RESUME ANALYZER", font_size=48, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide1, Inches(1.5), Inches(3.0), Inches(10.3), Inches(1),
             "AND BUILDER", font_size=48, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# Accent line
add_accent_line(slide1, Inches(4.5), Inches(4.2), Inches(4.3), BRIGHT_GOLD)

# Subtitle
add_text_box(slide1, Inches(1.5), Inches(4.5), Inches(10.3), Inches(0.8),
             "Modernizing Recruitment with Direct Context AI Analysis", font_size=20,
             color=WHITE, bold=False, alignment=PP_ALIGN.CENTER, font_name="Calibri")

# Bottom info
add_text_box(slide1, Inches(1.5), Inches(5.8), Inches(10.3), Inches(0.5),
             "Powered by Google Gemini 2.5 Flash  •  Python  •  Streamlit  •  SQLite",
             font_size=13, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER, font_name="Calibri")

add_text_box(slide1, Inches(1.5), Inches(6.4), Inches(10.3), Inches(0.5),
             "Gurudas Sunil Kadam  |  Academic Year 2025–2026",
             font_size=12, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER, font_name="Calibri")


# ═══════════════════════════════════════════════
# SLIDE 2: PROJECT ARCHITECTURE
# ═══════════════════════════════════════════════

slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide2, IMAGES[2])
add_dark_overlay(slide2)

# Section title
add_text_box(slide2, Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.7),
             "PROJECT ARCHITECTURE", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide2, Inches(0.8), Inches(1.0), Inches(11.7), Inches(0.5),
             "Direct Context AI Analysis  —  Not RAG", font_size=16,
             color=NEON_BLUE, alignment=PP_ALIGN.CENTER, font_name="Calibri")

# Three steps with frosted panels
step_width = Inches(3.4)
step_height = Inches(3.5)
gap = Inches(0.5)
start_left = Inches(0.8)
step_top = Inches(2.0)

steps = [
    ("01", "EXTRACT TEXT", "Upload PDF/DOCX resume.\nDual-parser architecture:\nPyPDF2 (primary) +\npdfplumber (fallback).\nMinimum 50-char threshold."),
    ("02", "INJECT DIRECT\nCONTEXT", "Full resume text injected\ninto engineered prompt.\nPersona: Expert ATS Analyzer.\nOutput schema: Strict JSON.\nNo retrieval needed."),
    ("03", "GENERATE\nANALYSIS", "Gemini 2.5 Flash returns:\n• ATS Score (0–100)\n• Skills Identified\n• Missing Skills\n• Keyword Suggestions\n• Improvement Tips"),
]

for i, (num, title, desc) in enumerate(steps):
    left = start_left + i * (step_width + gap)
    panel = add_frosted_panel(slide2, left, step_top, step_width, step_height, GOLD)

    # Step number
    add_text_box(slide2, left + Inches(0.2), step_top + Inches(0.15), Inches(0.8), Inches(0.5),
                 num, font_size=28, color=BRIGHT_GOLD, bold=True, font_name="Calibri Light")
    # Step title
    add_text_box(slide2, left + Inches(0.2), step_top + Inches(0.6), step_width - Inches(0.4), Inches(0.9),
                 title, font_size=18, color=WHITE, bold=True, font_name="Calibri")
    # Step description
    add_text_box(slide2, left + Inches(0.2), step_top + Inches(1.5), step_width - Inches(0.4), Inches(2.0),
                 desc, font_size=12, color=LIGHT_GRAY, font_name="Calibri")

# Arrow indicators between panels
for i in range(2):
    arrow_left = start_left + (i + 1) * step_width + i * gap + Inches(0.05)
    add_text_box(slide2, arrow_left, step_top + Inches(1.3), gap, Inches(0.5),
                 "→", font_size=30, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER)

# Bottom note
add_text_box(slide2, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.5),
             "Key Differentiator:  Resume text is injected directly into the prompt — no vector DB, no embeddings, no retrieval pipeline.",
             font_size=11, color=NEON_BLUE, alignment=PP_ALIGN.CENTER, font_name="Calibri")


# ═══════════════════════════════════════════════
# SLIDE 3: ADMIN ANALYTICS DASHBOARD
# ═══════════════════════════════════════════════

slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide3, IMAGES[3])
add_dark_overlay(slide3)

add_text_box(slide3, Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.7),
             "ADMIN ANALYTICS DASHBOARD", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide3, Inches(0.8), Inches(1.0), Inches(11.7), Inches(0.4),
             "Real-Time System Intelligence  •  Role-Based Access Control",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER, font_name="Calibri")

# Three metric panels
metrics = [
    ("TOTAL UPLOADS", "2", "Resume files processed"),
    ("AVERAGE ATS SCORE", "86.5%", "Across all analyses"),
    ("TOP TECH SKILL", "Python", "Most frequently detected"),
]

panel_w = Inches(3.4)
panel_h = Inches(2.2)
panel_top = Inches(1.8)

for i, (label, value, sub) in enumerate(metrics):
    left = Inches(0.8) + i * (panel_w + Inches(0.5))
    add_frosted_panel(slide3, left, panel_top, panel_w, panel_h, BRIGHT_GOLD)
    add_text_box(slide3, left + Inches(0.3), panel_top + Inches(0.2), panel_w - Inches(0.6), Inches(0.4),
                 label, font_size=12, color=LIGHT_GRAY, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide3, left + Inches(0.3), panel_top + Inches(0.7), panel_w - Inches(0.6), Inches(0.8),
                 value, font_size=40, color=BRIGHT_GOLD, bold=True, alignment=PP_ALIGN.CENTER, font_name="Calibri Light")
    add_text_box(slide3, left + Inches(0.3), panel_top + Inches(1.6), panel_w - Inches(0.6), Inches(0.4),
                 sub, font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Chart descriptions
chart_top = Inches(4.4)
charts = [
    ("📊  Top 10 Skills Bar Chart", "Aggregates skills from all\nanalyzed resumes using\nCounter.most_common(10)"),
    ("🥧  ATS Score Distribution", "Pie chart segmentation:\nLow (<50) • Medium (50-75)\nHigh (>75)"),
    ("📈  Upload Trend Over Time", "Line chart tracking daily\nresume uploads via SQL\nGROUP BY date query"),
]

for i, (title, desc) in enumerate(charts):
    left = Inches(0.8) + i * (panel_w + Inches(0.5))
    add_frosted_panel(slide3, left, chart_top, panel_w, Inches(1.8), NEON_BLUE)
    add_text_box(slide3, left + Inches(0.2), chart_top + Inches(0.15), panel_w - Inches(0.4), Inches(0.4),
                 title, font_size=13, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
    add_text_box(slide3, left + Inches(0.2), chart_top + Inches(0.6), panel_w - Inches(0.4), Inches(1.1),
                 desc, font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Report downloads note
add_text_box(slide3, Inches(0.8), Inches(6.6), Inches(11.7), Inches(0.4),
             "Admin can download 5 PDF Reports per resume:  Summary  •  ATS Score  •  Skills Gap  •  Keyword Optimization  •  Improvements",
             font_size=11, color=GOLD, alignment=PP_ALIGN.CENTER, font_name="Calibri")


# ═══════════════════════════════════════════════
# SLIDE 4: AI ANALYSIS OUTPUT
# ═══════════════════════════════════════════════

slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide4, IMAGES[4])
add_dark_overlay(slide4)

add_text_box(slide4, Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.7),
             "AI ANALYSIS OUTPUT", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide4, Inches(0.8), Inches(1.0), Inches(11.7), Inches(0.4),
             "Before & After:  The Impact of ATS Optimization",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# TOP PANEL — Low Score
panel_left = Inches(1.2)
panel_w = Inches(10.9)

add_frosted_panel(slide4, panel_left, Inches(1.7), panel_w, Inches(2.2), SOFT_RED)
add_text_box(slide4, panel_left + Inches(0.3), Inches(1.8), Inches(3), Inches(0.4),
             "BEFORE OPTIMIZATION", font_size=14, color=SOFT_RED, bold=True)
add_text_box(slide4, panel_left + Inches(0.3), Inches(2.2), Inches(2.5), Inches(1),
             "ATS SCORE", font_size=11, color=LIGHT_GRAY)
add_text_box(slide4, panel_left + Inches(0.3), Inches(2.5), Inches(2.5), Inches(0.8),
             "34 / 100", font_size=36, color=SOFT_RED, bold=True, font_name="Calibri Light")

add_bullet_list(slide4, panel_left + Inches(4.5), Inches(2.1), Inches(3), Inches(1.5),
                ["Missing key technical skills", "No quantifiable achievements", "Poor keyword density"],
                font_size=12, color=LIGHT_GRAY, bullet_char="✗")

add_bullet_list(slide4, panel_left + Inches(7.8), Inches(2.1), Inches(3), Inches(1.5),
                ["Non-standard formatting", "No professional summary", "Generic action verbs"],
                font_size=12, color=LIGHT_GRAY, bullet_char="✗")

# BOTTOM PANEL — High Score
add_frosted_panel(slide4, panel_left, Inches(4.3), panel_w, Inches(2.2), BRIGHT_GOLD)
add_text_box(slide4, panel_left + Inches(0.3), Inches(4.4), Inches(3), Inches(0.4),
             "AFTER OPTIMIZATION", font_size=14, color=BRIGHT_GOLD, bold=True)
add_text_box(slide4, panel_left + Inches(0.3), Inches(4.8), Inches(2.5), Inches(1),
             "ATS SCORE", font_size=11, color=LIGHT_GRAY)
add_text_box(slide4, panel_left + Inches(0.3), Inches(5.1), Inches(2.5), Inches(0.8),
             "88 / 100", font_size=36, color=BRIGHT_GOLD, bold=True, font_name="Calibri Light")

add_bullet_list(slide4, panel_left + Inches(4.5), Inches(4.7), Inches(3), Inches(1.5),
                ["Python, SQL, ML identified", "Quantified achievements", "Strong keyword match"],
                font_size=12, color=LIGHT_GRAY, bullet_char="✓")

add_bullet_list(slide4, panel_left + Inches(7.8), Inches(4.7), Inches(3), Inches(1.5),
                ["ATS-friendly structure", "Professional summary added", "Action verbs optimized"],
                font_size=12, color=LIGHT_GRAY, bullet_char="✓")

# Bottom label
add_text_box(slide4, Inches(0.8), Inches(6.7), Inches(11.7), Inches(0.4),
             "Analysis powered by Gemini 2.5 Flash  •  Structured JSON output  •  6 evaluation dimensions",
             font_size=11, color=NEON_BLUE, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════
# SLIDE 5: SYSTEM PIPELINE
# ═══════════════════════════════════════════════

slide5 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide5, IMAGES[5])
add_dark_overlay(slide5)

add_text_box(slide5, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.7),
             "SYSTEM PIPELINE", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide5, Inches(0.8), Inches(0.9), Inches(11.7), Inches(0.4),
             "End-to-End Data Flow  •  DFD Level 1 Architecture",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Vertical process flow
pipeline_steps = [
    ("1.0", "USER AUTH", "Login / Register  •  SHA-256 Hashing  •  RBAC Role Check", NEON_BLUE),
    ("2.0", "RESUME UPLOAD", "File Upload  •  PyPDF2 + pdfplumber  •  Text Extraction", WHITE),
    ("3.0", "AI INFERENCE", "Prompt Engineering  •  Gemini 2.5 Flash  •  JSON Parsing", BRIGHT_GOLD),
    ("4.0", "RESULT STORAGE", "SQLite Persistence  •  Analysis Table  •  Historical Tracking", WHITE),
    ("5.0", "OUTPUT", "User Dashboard  •  Admin Analytics  •  5 PDF Reports", NEON_BLUE),
]

step_w = Inches(10)
step_h = Inches(0.85)
start_top = Inches(1.6)
left = Inches(1.65)

for i, (num, title, desc, accent) in enumerate(pipeline_steps):
    top = start_top + i * (step_h + Inches(0.18))
    panel = add_frosted_panel(slide5, left, top, step_w, step_h, accent)

    add_text_box(slide5, left + Inches(0.2), top + Inches(0.08), Inches(0.7), Inches(0.35),
                 num, font_size=16, color=accent, bold=True, font_name="Calibri Light")
    add_text_box(slide5, left + Inches(1.0), top + Inches(0.08), Inches(2.5), Inches(0.35),
                 title, font_size=16, color=WHITE, bold=True)
    add_text_box(slide5, left + Inches(3.8), top + Inches(0.12), Inches(6), Inches(0.35),
                 desc, font_size=12, color=LIGHT_GRAY)

    # Connection arrow
    if i < len(pipeline_steps) - 1:
        add_text_box(slide5, left + Inches(0.2), top + step_h - Inches(0.05), Inches(0.7), Inches(0.35),
                     "↓", font_size=16, color=GOLD, bold=True, alignment=PP_ALIGN.CENTER)

# Tech stack footer
add_text_box(slide5, Inches(0.8), Inches(6.8), Inches(11.7), Inches(0.4),
             "Python  •  Streamlit  •  SQLite  •  google-generativeai  •  PyPDF2  •  pdfplumber  •  ReportLab  •  Matplotlib",
             font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════
# SLIDE 6: DATABASE DESIGN
# ═══════════════════════════════════════════════

slide6 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide6, IMAGES[6])
add_dark_overlay(slide6)

add_text_box(slide6, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.7),
             "DATABASE DESIGN", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide6, Inches(0.8), Inches(0.9), Inches(11.7), Inches(0.4),
             "SINGLE-FILE, SECURE SQLite STORAGE  •  4 Relational Tables",
             font_size=14, color=NEON_BLUE, alignment=PP_ALIGN.CENTER)

# 4 table panels (2x2 grid)
tables_data = [
    ("USERS", "id  INTEGER  PK\nname  TEXT  NOT NULL\nemail  TEXT  UNIQUE\npassword  TEXT  (SHA-256)\nrole  TEXT  DEFAULT 'user'"),
    ("RESUMES", "id  INTEGER  PK\nuser_id  INTEGER  FK→users\nfile_name  TEXT\nupload_date  DATETIME\nextracted_text  TEXT"),
    ("ANALYSIS", "id  INTEGER  PK\nresume_id  INTEGER  FK→resumes\nats_score  INTEGER\nsummary  TEXT\nskills  TEXT (JSON)\nmissing_skills  TEXT (JSON)\nsuggestions  TEXT (JSON)"),
    ("REPORTS", "id  INTEGER  PK\nresume_id  INTEGER  FK→resumes\nreport_type  TEXT\ncontent  TEXT\ncreated_at  DATETIME"),
]

for i, (tname, cols) in enumerate(tables_data):
    row = i // 2
    col = i % 2
    left = Inches(0.8) + col * Inches(6.2)
    top = Inches(1.6) + row * Inches(2.7)
    pw = Inches(5.7)
    ph = Inches(2.4)

    add_frosted_panel(slide6, left, top, pw, ph, GOLD)
    add_text_box(slide6, left + Inches(0.2), top + Inches(0.1), pw - Inches(0.4), Inches(0.4),
                 tname, font_size=16, color=BRIGHT_GOLD, bold=True)
    add_accent_line(slide6, left + Inches(0.2), top + Inches(0.5), Inches(2), GOLD)
    add_text_box(slide6, left + Inches(0.2), top + Inches(0.6), pw - Inches(0.4), Inches(1.6),
                 cols, font_size=11, color=LIGHT_GRAY, font_name="Consolas")

# Relationships note
add_text_box(slide6, Inches(0.8), Inches(7.0), Inches(11.7), Inches(0.3),
             "Relationships:  USERS ──1:N──► RESUMES ──1:1──► ANALYSIS  •  RESUMES ──1:N──► REPORTS",
             font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER, font_name="Consolas")


# ═══════════════════════════════════════════════
# SLIDE 7: CONCLUSION & LIMITATIONS
# ═══════════════════════════════════════════════

slide7 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide7, IMAGES[7])
add_dark_overlay(slide7)

add_text_box(slide7, Inches(0.8), Inches(0.3), Inches(11.7), Inches(0.7),
             "CONCLUSION & FUTURE ROADMAP", font_size=32, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

# Left panel — Limitations
left_panel_l = Inches(0.8)
panel_w = Inches(5.5)
panel_h = Inches(4.8)
panel_top = Inches(1.4)

add_frosted_panel(slide7, left_panel_l, panel_top, panel_w, panel_h, SOFT_RED)
add_text_box(slide7, left_panel_l + Inches(0.3), panel_top + Inches(0.2), panel_w - Inches(0.6), Inches(0.4),
             "CURRENT LIMITATIONS", font_size=16, color=SOFT_RED, bold=True)
add_accent_line(slide7, left_panel_l + Inches(0.3), panel_top + Inches(0.6), Inches(3), SOFT_RED)

add_bullet_list(slide7, left_panel_l + Inches(0.3), panel_top + Inches(0.8), panel_w - Inches(0.6), Inches(3.5),
                ["Requires Internet for Gemini API calls",
                 "SQLite limited to ~100 concurrent users",
                 "No OCR for scanned/image-based PDFs",
                 "English language only",
                 "ATS score may vary ±5 across runs",
                 "SHA-256 hashing (no salting)",
                 "Single resume template in builder"],
                font_size=13, color=LIGHT_GRAY, bullet_char="⚠")

# Right panel — Future
right_panel_l = Inches(7.0)
add_frosted_panel(slide7, right_panel_l, panel_top, panel_w, panel_h, SOFT_GREEN)
add_text_box(slide7, right_panel_l + Inches(0.3), panel_top + Inches(0.2), panel_w - Inches(0.6), Inches(0.4),
             "FUTURE ENHANCEMENTS", font_size=16, color=SOFT_GREEN, bold=True)
add_accent_line(slide7, right_panel_l + Inches(0.3), panel_top + Inches(0.6), Inches(3), SOFT_GREEN)

add_bullet_list(slide7, right_panel_l + Inches(0.3), panel_top + Inches(0.8), panel_w - Inches(0.6), Inches(3.5),
                ["Job Description matching & comparison",
                 "Tesseract OCR for scanned PDFs",
                 "Multi-language resume support",
                 "Cloud deployment (AWS / GCP)",
                 "bcrypt with salt for passwords",
                 "Multiple resume templates",
                 "AI-powered cover letter generator"],
                font_size=13, color=LIGHT_GRAY, bullet_char="✦")

# Bottom conclusion
add_text_box(slide7, Inches(0.8), Inches(6.6), Inches(11.7), Inches(0.5),
             "\"This project demonstrates that Generative AI can democratize access to professional resume optimization tools.\"",
             font_size=13, color=GOLD, alignment=PP_ALIGN.CENTER, font_name="Calibri")


# ═══════════════════════════════════════════════
# SLIDE 8: Q&A
# ═══════════════════════════════════════════════

slide8 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg_image(slide8, IMAGES[8])
add_dark_overlay(slide8)

add_text_box(slide8, Inches(1.5), Inches(2.0), Inches(10.3), Inches(1.2),
             "QUESTIONS", font_size=52, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_text_box(slide8, Inches(1.5), Inches(3.2), Inches(10.3), Inches(0.8),
             "&  DISCUSSION", font_size=52, color=GOLD, bold=True,
             alignment=PP_ALIGN.CENTER, font_name="Calibri Light")

add_accent_line(slide8, Inches(4.5), Inches(4.3), Inches(4.3), BRIGHT_GOLD)

add_text_box(slide8, Inches(1.5), Inches(4.7), Inches(10.3), Inches(0.5),
             "Thank you for your attention", font_size=20, color=WHITE,
             alignment=PP_ALIGN.CENTER, font_name="Calibri")

add_text_box(slide8, Inches(1.5), Inches(5.8), Inches(10.3), Inches(0.8),
             "Acknowledgements\nProject Guide  •  Institution  •  Google Gemini  •  Open Source Community",
             font_size=13, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER, font_name="Calibri")

add_text_box(slide8, Inches(1.5), Inches(6.8), Inches(10.3), Inches(0.4),
             "Gurudas Sunil Kadam  |  kadamguru23@gmail.com",
             font_size=12, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)


# ──────────────────────────────────────────────
# SAVE
# ──────────────────────────────────────────────
prs.save(OUTPUT_PATH)
print(f"\n✅ Premium PPT saved to:\n   {OUTPUT_PATH}")
print(f"\n📊 Total Slides: {len(prs.slides)}")
print(f"🎨 Images used: {sum(1 for v in IMAGES.values() if v)}")
