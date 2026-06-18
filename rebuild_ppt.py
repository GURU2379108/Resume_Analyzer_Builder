"""
Rebuild the 14-slide PPT with:
1. Slides reordered: Conclusion & Q&A moved to end
2. Flowchart, ERD, DFDs redrawn with traditional academic shapes
   (ovals, rectangles, diamonds, arrows) matching the user's reference image.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import os, glob, copy

# ──────────────────────────────────────────────
INPUT_PPT = r"C:\Users\hp\Desktop\AI\Resume_Analyzer_Builder\AI_Resume_Analyzer_Full_14_Slides.pptx"
OUTPUT_PPT = r"C:\Users\hp\Desktop\AI\Resume_Analyzer_Builder\AI_Resume_Analyzer_Final_Presentation.pptx"

GOLD = RGBColor(0xD4, 0xAF, 0x37)
BRIGHT_GOLD = RGBColor(0xFF, 0xD7, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
DARK_BG = RGBColor(0x08, 0x0C, 0x18)
NEON_BLUE = RGBColor(0x00, 0x9E, 0xFF)
PANEL_FILL = RGBColor(0x12, 0x1A, 0x2E)
DIAMOND_FILL = RGBColor(0x1A, 0x25, 0x3A)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation(INPUT_PPT)

# ═══════════════════════════════════════════════
# STEP 1: REORDER SLIDES
# Move slide index 6 (Conclusion) and 7 (Q&A) to end
# ═══════════════════════════════════════════════
sldIdLst = prs.slides._sldIdLst
slide_elems = list(sldIdLst)

# Current: 0-Title,1-Arch,2-Admin,3-AI,4-Pipeline,5-DB, 6-Concl,7-QA, 8-Flow,9-ERD,10-DFD0,11-DFD1,12-DFD2,13-Refs
# Target:  0-Title,1-Arch,2-Admin,3-AI,4-Pipeline,5-DB, 6-Flow,7-ERD,8-DFD0,9-DFD1,10-DFD2,11-Refs, 12-Concl,13-QA

concl_elem = slide_elems[6]
qa_elem = slide_elems[7]

sldIdLst.remove(concl_elem)
sldIdLst.remove(qa_elem)
sldIdLst.append(concl_elem)
sldIdLst.append(qa_elem)

print("Slides reordered: Conclusion and Q&A moved to end.")

# ═══════════════════════════════════════════════
# HELPERS for traditional diagram shapes
# ═══════════════════════════════════════════════

def clear_slide(slide):
    """Remove all shapes from a slide."""
    sp_tree = slide.shapes._spTree
    for sp in list(sp_tree):
        if sp.tag.endswith('}sp') or sp.tag.endswith('}pic') or sp.tag.endswith('}grpSp'):
            sp_tree.remove(sp)

def add_dark_bg(slide):
    """Full dark background rectangle."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(0), Emu(0), SLIDE_W, SLIDE_H)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0x06, 0x09, 0x14)
    shape.line.fill.background()

def draw_oval(slide, left, top, w, h, text, fill=PANEL_FILL, border=GOLD, text_color=WHITE, font_size=11):
    """Draw an oval (start/end node)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = border
    shape.line.width = Pt(1.5)
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = text_color
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    return shape

def draw_rect(slide, left, top, w, h, text, fill=PANEL_FILL, border=GOLD, text_color=WHITE, font_size=11):
    """Draw a rectangle (process node)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = border
    shape.line.width = Pt(1.5)
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = text_color
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    return shape

def draw_diamond(slide, left, top, w, h, text, fill=DIAMOND_FILL, border=BRIGHT_GOLD, text_color=WHITE, font_size=10):
    """Draw a diamond (decision node)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.DIAMOND, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = border
    shape.line.width = Pt(2)
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = text_color
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    return shape

def draw_arrow_v(slide, cx, top, length, color=NEON_BLUE):
    """Vertical arrow line."""
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, cx - Pt(1), top, Pt(2), length)
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()
    # arrowhead
    head = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, cx - Pt(5), top + length - Pt(1), Pt(10), Pt(8))
    head.fill.solid()
    head.fill.fore_color.rgb = color
    head.line.fill.background()

def draw_arrow_h(slide, left, cy, length, color=NEON_BLUE, direction="right"):
    """Horizontal arrow line."""
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, cy - Pt(1), length, Pt(2))
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()

def add_label(slide, left, top, w, h, text, font_size=10, color=LIGHT_GRAY, bold=False):
    """Small text label."""
    txBox = slide.shapes.add_textbox(left, top, w, h)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER

def add_title_bar(slide, text, subtitle=""):
    """Standard slide title."""
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12.3), Inches(0.55))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(30)
    p.font.color.rgb = GOLD
    p.font.bold = True
    p.font.name = "Calibri Light"
    p.alignment = PP_ALIGN.CENTER
    if subtitle:
        txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(0.65), Inches(12.3), Inches(0.3))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = subtitle
        p2.font.size = Pt(13)
        p2.font.color.rgb = LIGHT_GRAY
        p2.font.name = "Calibri"
        p2.alignment = PP_ALIGN.CENTER

def draw_circle_process(slide, left, top, size, pid, plabel, border=NEON_BLUE):
    """DFD circle process node."""
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL_FILL
    shape.line.color.rgb = border
    shape.line.width = Pt(1.5)
    # Process ID
    add_label(slide, left, top + Inches(0.1), size, Inches(0.25), pid, font_size=12, color=border, bold=True)
    # Label
    add_label(slide, left, top + Inches(0.35), size, Inches(0.4), plabel, font_size=9, color=WHITE, bold=True)

def draw_datastore(slide, left, top, w, h, sid, sname, border=GOLD):
    """DFD data store (open-ended rectangle with parallel lines)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL_FILL
    shape.line.color.rgb = border
    shape.line.width = Pt(1.5)
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"{sid} | {sname}"
    p.font.size = Pt(10)
    p.font.color.rgb = BRIGHT_GOLD
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER

def draw_ext_entity(slide, left, top, w, h, text, border=LIGHT_GRAY):
    """DFD external entity (rectangle)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0x18, 0x22, 0x38)
    shape.line.color.rgb = border
    shape.line.width = Pt(2)
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(12)
    p.font.color.rgb = WHITE
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER


# ═══════════════════════════════════════════════
# STEP 2: REBUILD SLIDE 6 (FLOWCHART) — Traditional Style
# After reorder, flowchart is at index 6
# ═══════════════════════════════════════════════
s_flow = prs.slides[6]
clear_slide(s_flow)
add_dark_bg(s_flow)
add_title_bar(s_flow, "SYSTEM FLOWCHART", "Traditional Operational Pipeline")

# Layout matching the user's reference image exactly
# Center elements
box_w = Inches(1.9)
box_h = Inches(0.42)
gap_v = Inches(0.12)  # vertical gap between arrow and next box
arrow_len = Inches(0.22)

# Start oval - top center
start_cx = Inches(6.0)
start_y = Inches(1.1)
draw_oval(s_flow, start_cx, start_y, Inches(1.3), Inches(0.45), "Start", border=BRIGHT_GOLD, text_color=BRIGHT_GOLD)

# Arrow down from Start
a1_top = start_y + Inches(0.45)
draw_arrow_v(s_flow, start_cx + Inches(0.65), a1_top, arrow_len)

# Login/Register
lr_y = a1_top + arrow_len
draw_rect(s_flow, start_cx - Inches(0.3), lr_y, box_w, box_h, "Login / Register", border=GOLD)
draw_arrow_v(s_flow, start_cx + Inches(0.65), lr_y + box_h, arrow_len)

# Role Decision diamond
dia_y = lr_y + box_h + arrow_len
dia_w = Inches(2.2)
dia_h = Inches(1.1)
dia_cx = start_cx - Inches(0.15)
draw_diamond(s_flow, dia_cx, dia_y, dia_w, dia_h, "Role\nDecision", border=BRIGHT_GOLD, text_color=BRIGHT_GOLD)

# Branch labels
add_label(s_flow, dia_cx - Inches(1.5), dia_y + Inches(0.7), Inches(1.4), Inches(0.3),
          "User", font_size=12, color=NEON_BLUE, bold=True)
add_label(s_flow, dia_cx + dia_w + Inches(0.1), dia_y + Inches(0.7), Inches(1.4), Inches(0.3),
          "Admin", font_size=12, color=BRIGHT_GOLD, bold=True)

# Left branch horizontal line from diamond to user column
user_col_cx = Inches(3.0)  # center of user column
admin_col_cx = Inches(9.2)  # center of admin column

# Horizontal lines from diamond sides
draw_arrow_h(s_flow, user_col_cx + box_w / 2, dia_y + dia_h / 2, dia_cx - user_col_cx - box_w / 2 + Inches(0.1), NEON_BLUE)
draw_arrow_h(s_flow, dia_cx + dia_w - Inches(0.1), dia_y + dia_h / 2, admin_col_cx - dia_cx - dia_w + box_w / 2 + Inches(0.1), BRIGHT_GOLD)

# === LEFT COLUMN: USER JOURNEY ===
user_steps = [
    "Upload Resume",
    "Parse Resume",
    "AI Analysis\n(Gemini API)",
    "Display Results",
    "Resume Builder",
    "Download Resume",
]

col_start_y = dia_y + dia_h / 2 + Inches(0.15)
# Vertical line down to first box
draw_arrow_v(s_flow, user_col_cx + box_w / 2, col_start_y, Inches(0.2), NEON_BLUE)

for i, step in enumerate(user_steps):
    y = col_start_y + Inches(0.2) + i * (box_h + arrow_len + Inches(0.08))
    draw_rect(s_flow, user_col_cx, y, box_w, box_h, step, border=NEON_BLUE, font_size=10)
    if i < len(user_steps) - 1:
        draw_arrow_v(s_flow, user_col_cx + box_w / 2, y + box_h, arrow_len, NEON_BLUE)

# End oval for user
end_user_y = col_start_y + Inches(0.2) + len(user_steps) * (box_h + arrow_len + Inches(0.08)) - Inches(0.08)
draw_arrow_v(s_flow, user_col_cx + box_w / 2, end_user_y - arrow_len + Inches(0.08), arrow_len, NEON_BLUE)
draw_oval(s_flow, user_col_cx + Inches(0.35), end_user_y + Inches(0.05), Inches(1.2), Inches(0.4), "End", border=NEON_BLUE, text_color=NEON_BLUE)

# === RIGHT COLUMN: ADMIN OPERATIONS ===
admin_steps = [
    "Admin Dashboard",
    "View Users",
    "View Analysis",
    "Generate Reports",
    "Download Reports",
    "View Charts",
]

draw_arrow_v(s_flow, admin_col_cx + box_w / 2, col_start_y, Inches(0.2), BRIGHT_GOLD)

for i, step in enumerate(admin_steps):
    y = col_start_y + Inches(0.2) + i * (box_h + arrow_len + Inches(0.08))
    draw_rect(s_flow, admin_col_cx, y, box_w, box_h, step, border=BRIGHT_GOLD, font_size=10)
    if i < len(admin_steps) - 1:
        draw_arrow_v(s_flow, admin_col_cx + box_w / 2, y + box_h, arrow_len, BRIGHT_GOLD)

# End oval for admin
draw_arrow_v(s_flow, admin_col_cx + box_w / 2, end_user_y - arrow_len + Inches(0.08), arrow_len, BRIGHT_GOLD)
draw_oval(s_flow, admin_col_cx + Inches(0.35), end_user_y + Inches(0.05), Inches(1.2), Inches(0.4), "End", border=BRIGHT_GOLD, text_color=BRIGHT_GOLD)

print("Slide 7 (Flowchart) rebuilt with traditional shapes.")


# ═══════════════════════════════════════════════
# STEP 3: REBUILD SLIDE 7 (ERD) — Traditional Style
# ═══════════════════════════════════════════════
s_erd = prs.slides[7]
clear_slide(s_erd)
add_dark_bg(s_erd)
add_title_bar(s_erd, "ENTITY-RELATIONSHIP DIAGRAM", "Database Schema -- SQLite 3.x")

# Four entity boxes with columns listed inside
ent_data = [
    ("USERS", [
        "id  INTEGER  [PK]",
        "name  TEXT",
        "email  TEXT  [UNIQUE]",
        "password  TEXT",
        "role  TEXT",
    ]),
    ("RESUMES", [
        "id  INTEGER  [PK]",
        "user_id  INTEGER  [FK]",
        "file_name  TEXT",
        "upload_date  DATETIME",
        "extracted_text  TEXT",
    ]),
    ("ANALYSIS", [
        "id  INTEGER  [PK]",
        "resume_id  INTEGER  [FK]",
        "ats_score  INTEGER",
        "summary  TEXT",
        "skills  TEXT (JSON)",
        "missing_skills  TEXT",
        "suggestions  TEXT",
    ]),
    ("REPORTS", [
        "id  INTEGER  [PK]",
        "resume_id  INTEGER  [FK]",
        "report_type  TEXT",
        "content  TEXT",
        "created_at  DATETIME",
    ]),
]

ent_w = Inches(2.6)
header_h = Inches(0.45)
row_h = Inches(0.28)
ent_gap = Inches(0.6)
total_w = 4 * ent_w + 3 * ent_gap
start_x = (Inches(13.333) - total_w) / 2
ent_top = Inches(1.5)

for i, (ename, ecols) in enumerate(ent_data):
    left = start_x + i * (ent_w + ent_gap)
    total_h = header_h + len(ecols) * row_h + Inches(0.1)

    # Entity header
    header = slide_shapes = s_erd.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, ent_top, ent_w, header_h)
    header.fill.solid()
    header.fill.fore_color.rgb = RGBColor(0x1A, 0x25, 0x3A)
    header.line.color.rgb = GOLD
    header.line.width = Pt(2)
    tf = header.text_frame
    p = tf.paragraphs[0]
    p.text = ename
    p.font.size = Pt(14)
    p.font.color.rgb = BRIGHT_GOLD
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER

    # Column rows
    body = s_erd.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, ent_top + header_h, ent_w, len(ecols) * row_h + Inches(0.1))
    body.fill.solid()
    body.fill.fore_color.rgb = PANEL_FILL
    body.line.color.rgb = GOLD
    body.line.width = Pt(1)

    for j, col_text in enumerate(ecols):
        cy = ent_top + header_h + Inches(0.05) + j * row_h
        add_label(s_erd, left + Inches(0.1), cy, ent_w - Inches(0.2), row_h,
                  col_text, font_size=9, color=LIGHT_GRAY)

    # Store bottom Y for relationship lines
    bottom_y = ent_top + header_h + len(ecols) * row_h + Inches(0.1)

# Relationship lines between entities
line_y = ent_top + header_h + Inches(0.15)

# USERS --> RESUMES (1:N)
u_right = start_x + ent_w
r_left = start_x + ent_w + ent_gap
draw_arrow_h(s_erd, u_right, line_y + Inches(0.3), ent_gap, BRIGHT_GOLD)
add_label(s_erd, u_right, line_y - Inches(0.05), ent_gap, Inches(0.3),
          "1 : N", font_size=11, color=BRIGHT_GOLD, bold=True)
add_label(s_erd, u_right, line_y + Inches(0.35), ent_gap, Inches(0.25),
          "uploads", font_size=8, color=LIGHT_GRAY)

# RESUMES --> ANALYSIS (1:1)
r_right = start_x + 2 * ent_w + ent_gap
a_left = start_x + 2 * ent_w + 2 * ent_gap
draw_arrow_h(s_erd, r_right, line_y + Inches(0.3), ent_gap, BRIGHT_GOLD)
add_label(s_erd, r_right, line_y - Inches(0.05), ent_gap, Inches(0.3),
          "1 : 1", font_size=11, color=BRIGHT_GOLD, bold=True)
add_label(s_erd, r_right, line_y + Inches(0.35), ent_gap, Inches(0.25),
          "has", font_size=8, color=LIGHT_GRAY)

# RESUMES --> REPORTS (1:N) - draw below
rp_right = start_x + ent_w + ent_gap + ent_w  # right edge of RESUMES
rp_left = start_x + 3 * ent_w + 3 * ent_gap   # left edge of REPORTS
# Skip ANALYSIS, draw a line from RESUMES bottom to REPORTS bottom
rep_line_y = ent_top + header_h + 5 * row_h + Inches(0.3)
draw_arrow_h(s_erd, start_x + 2 * ent_w + 2 * ent_gap - Inches(0.0), rep_line_y, ent_gap, BRIGHT_GOLD)

# Skip label — already have ANALYSIS between them. Add label below ANALYSIS
reports_left = start_x + 3 * (ent_w + ent_gap)
# Draw a connecting path from RESUMES to REPORTS (below the entities)
path_y = ent_top + header_h + 6 * row_h + Inches(0.4)
# Horizontal line from RESUMES center down and across to REPORTS
res_cx = start_x + ent_w + ent_gap + ent_w / 2
rep_cx = reports_left + ent_w / 2
res_bottom = ent_top + header_h + 5 * row_h + Inches(0.1)

draw_arrow_v(s_erd, res_cx, res_bottom, Inches(0.3), NEON_BLUE)
draw_arrow_h(s_erd, res_cx, path_y, rep_cx - res_cx, NEON_BLUE)
draw_arrow_v(s_erd, rep_cx, ent_top + header_h + 5 * row_h + Inches(0.1), Inches(0.3), NEON_BLUE)
add_label(s_erd, res_cx + Inches(0.5), path_y - Inches(0.28), Inches(2), Inches(0.25),
          "1 : N  (generates)", font_size=10, color=NEON_BLUE, bold=True)

print("Slide 8 (ERD) rebuilt with traditional shapes.")


# ═══════════════════════════════════════════════
# STEP 4: REBUILD SLIDE 8 (DFD Level 0) — Traditional
# ═══════════════════════════════════════════════
s_dfd0 = prs.slides[8]
clear_slide(s_dfd0)
add_dark_bg(s_dfd0)
add_title_bar(s_dfd0, "DFD LEVEL 0 -- CONTEXT DIAGRAM", "High-Level System Boundary")

# Center: large circle for the system
sys_size = Inches(2.8)
sys_x = (Inches(13.333) - sys_size) / 2
sys_y = Inches(2.5)
draw_circle_process(s_dfd0, sys_x, sys_y, sys_size, "0.0", "AI Resume\nAnalyzer\nSystem")
# Bigger label
add_label(s_dfd0, sys_x, sys_y + Inches(1.8), sys_size, Inches(0.3),
          "Python + Streamlit + SQLite", font_size=9, color=LIGHT_GRAY)

# Left: User entity
draw_ext_entity(s_dfd0, Inches(0.5), Inches(1.5), Inches(2.2), Inches(0.8), "USER\n(Job Seeker)")
# Left: Admin entity
draw_ext_entity(s_dfd0, Inches(0.5), Inches(4.8), Inches(2.2), Inches(0.8), "ADMIN")
# Right: Gemini API
draw_ext_entity(s_dfd0, Inches(10.6), Inches(3.0), Inches(2.2), Inches(0.9), "GEMINI\nAPI")

# Arrows: User -> System
draw_arrow_h(s_dfd0, Inches(2.7), Inches(1.9), sys_x - Inches(2.7), NEON_BLUE)
add_label(s_dfd0, Inches(2.8), Inches(1.5), Inches(2.5), Inches(0.3),
          "Resume + Credentials", font_size=9, color=NEON_BLUE, bold=True)

# System -> User
draw_arrow_h(s_dfd0, Inches(2.7), Inches(2.3), sys_x - Inches(2.7), NEON_BLUE)
add_label(s_dfd0, Inches(2.8), Inches(2.4), Inches(2.5), Inches(0.3),
          "Dashboard + Builder", font_size=9, color=NEON_BLUE, bold=True)

# Admin -> System
draw_arrow_h(s_dfd0, Inches(2.7), Inches(5.1), sys_x - Inches(2.7), BRIGHT_GOLD)
add_label(s_dfd0, Inches(2.8), Inches(4.7), Inches(2.5), Inches(0.3),
          "Credentials", font_size=9, color=BRIGHT_GOLD, bold=True)

# System -> Admin
draw_arrow_h(s_dfd0, Inches(2.7), Inches(5.5), sys_x - Inches(2.7), BRIGHT_GOLD)
add_label(s_dfd0, Inches(2.8), Inches(5.6), Inches(2.5), Inches(0.3),
          "Analytics + 5 Reports", font_size=9, color=BRIGHT_GOLD, bold=True)

# System -> Gemini
draw_arrow_h(s_dfd0, sys_x + sys_size, Inches(3.3), Inches(10.6) - sys_x - sys_size, BRIGHT_GOLD)
add_label(s_dfd0, Inches(9.0), Inches(2.9), Inches(2), Inches(0.3),
          "Prompt + Text -->", font_size=9, color=BRIGHT_GOLD, bold=True)

# Gemini -> System
draw_arrow_h(s_dfd0, sys_x + sys_size, Inches(3.8), Inches(10.6) - sys_x - sys_size, NEON_BLUE)
add_label(s_dfd0, Inches(9.0), Inches(3.9), Inches(2), Inches(0.3),
          "<-- JSON Response", font_size=9, color=NEON_BLUE, bold=True)

print("Slide 9 (DFD L0) rebuilt with traditional shapes.")


# ═══════════════════════════════════════════════
# STEP 5: REBUILD SLIDE 9 (DFD Level 1) — Traditional
# ═══════════════════════════════════════════════
s_dfd1 = prs.slides[9]
clear_slide(s_dfd1)
add_dark_bg(s_dfd1)
add_title_bar(s_dfd1, "DFD LEVEL 1 -- PROCESS DECOMPOSITION", "Detailed Process & Data Store Mapping")

# Top: External entities
draw_ext_entity(s_dfd1, Inches(0.3), Inches(1.2), Inches(1.5), Inches(0.6), "USER")
draw_ext_entity(s_dfd1, Inches(11.5), Inches(1.2), Inches(1.5), Inches(0.6), "ADMIN")

# Process circles (row)
procs = [
    ("1.0", "Auth &\nRole Check"),
    ("2.0", "Upload\n& Parse"),
    ("3.0", "AI\nAnalysis"),
    ("4.0", "User\nDashboard"),
    ("5.0", "Admin\nAnalytics"),
    ("6.0", "Report\nGen"),
]

proc_size = Inches(1.15)
proc_y = Inches(2.3)
proc_gap = Inches(0.7)
total_proc_w = 6 * proc_size + 5 * proc_gap
proc_start_x = (Inches(13.333) - total_proc_w) / 2

for i, (pid, plabel) in enumerate(procs):
    px = proc_start_x + i * (proc_size + proc_gap)
    draw_circle_process(s_dfd1, px, proc_y, proc_size, pid, plabel)

# Arrows from User to processes 1.0, 2.0, 4.0
u_right = Inches(1.8)
p1_left = proc_start_x
draw_arrow_h(s_dfd1, u_right, Inches(1.5), p1_left - u_right, NEON_BLUE)
add_label(s_dfd1, u_right, Inches(1.15), Inches(1.5), Inches(0.25),
          "Creds + Resume", font_size=8, color=NEON_BLUE)

# Arrows from Admin to processes 1.0, 5.0, 6.0
a_left = Inches(11.5)
p6_right = proc_start_x + 5 * (proc_size + proc_gap) + proc_size
draw_arrow_h(s_dfd1, p6_right, Inches(1.5), a_left - p6_right, BRIGHT_GOLD)
add_label(s_dfd1, Inches(10.0), Inches(1.15), Inches(1.5), Inches(0.25),
          "Credentials", font_size=8, color=BRIGHT_GOLD)

# Arrows between processes
for i in range(5):
    px_right = proc_start_x + i * (proc_size + proc_gap) + proc_size
    draw_arrow_h(s_dfd1, px_right, proc_y + proc_size / 2, proc_gap, GOLD)

# External: Gemini API
draw_ext_entity(s_dfd1, Inches(5.5), Inches(1.0), Inches(2.3), Inches(0.5), "Gemini 2.5 Flash API")
# Arrow from Gemini to process 3.0
p3_x = proc_start_x + 2 * (proc_size + proc_gap) + proc_size / 2
draw_arrow_v(s_dfd1, Inches(6.65), Inches(1.5), proc_y - Inches(1.5), BRIGHT_GOLD)

# Data stores row (below)
stores = [
    ("D1", "Users DB"),
    ("D2", "Resumes DB"),
    ("D3", "Analysis DB"),
    ("D4", "Reports DB"),
]

ds_w = Inches(2.2)
ds_h = Inches(0.5)
ds_y = Inches(4.3)
ds_gap = Inches(0.8)
total_ds_w = 4 * ds_w + 3 * ds_gap
ds_start_x = (Inches(13.333) - total_ds_w) / 2

for i, (sid, sname) in enumerate(stores):
    dx = ds_start_x + i * (ds_w + ds_gap)
    draw_datastore(s_dfd1, dx, ds_y, ds_w, ds_h, sid, sname)

# Arrows from processes down to data stores
connections = [
    (0, 0, "Verify"),    # Auth -> Users DB
    (1, 1, "Save"),      # Upload -> Resumes DB
    (2, 2, "Store"),     # AI Analysis -> Analysis DB
    (5, 3, "Write"),     # Report Gen -> Reports DB
]
for pi, di, lbl in connections:
    px_center = proc_start_x + pi * (proc_size + proc_gap) + proc_size / 2
    dx_center = ds_start_x + di * (ds_w + ds_gap) + ds_w / 2
    # Vertical arrow from process to somewhere, then horizontal
    draw_arrow_v(s_dfd1, px_center, proc_y + proc_size, ds_y - proc_y - proc_size, GOLD)

# Data flow labels
add_label(s_dfd1, Inches(0.3), Inches(5.2), Inches(12.7), Inches(0.3),
          "D1: Users DB  |  D2: Resumes DB  |  D3: Analysis DB  |  D4: Reports DB",
          font_size=10, color=BRIGHT_GOLD, bold=True)

# Bottom summary
add_label(s_dfd1, Inches(0.3), Inches(5.7), Inches(12.7), Inches(0.5),
          "User --> 1.0 Auth --> 2.0 Upload --> 3.0 AI (Gemini) --> 4.0 Dashboard  |  Admin --> 1.0 Auth --> 5.0 Analytics --> 6.0 Reports",
          font_size=10, color=LIGHT_GRAY)

print("Slide 10 (DFD L1) rebuilt with traditional shapes.")


# ═══════════════════════════════════════════════
# STEP 6: REBUILD SLIDE 10 (DFD Level 2) — Traditional
# ═══════════════════════════════════════════════
s_dfd2 = prs.slides[10]
clear_slide(s_dfd2)
add_dark_bg(s_dfd2)
add_title_bar(s_dfd2, "DFD LEVEL 2 -- SUB-PROCESS DECOMPOSITION", "Detailed View of Process 3.0 and Process 5.0")

# TOP SECTION: Process 3.0
sec_border = s_dfd2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.4), Inches(1.1), Inches(12.5), Inches(2.6))
sec_border.fill.solid()
sec_border.fill.fore_color.rgb = RGBColor(0x0A, 0x10, 0x1E)
sec_border.line.color.rgb = NEON_BLUE
sec_border.line.width = Pt(1.5)

add_label(s_dfd2, Inches(0.6), Inches(1.15), Inches(5), Inches(0.3),
          "PROCESS 3.0 :  AI ANALYSIS PIPELINE", font_size=13, color=NEON_BLUE, bold=True)

sub3_procs = ["3.1\nReceive\nText", "3.2\nBuild\nPrompt", "3.3\nCall\nGemini", "3.4\nStrip\nMarkdown", "3.5\nParse\nJSON", "3.6\nStore in\nDB"]
sub_size = Inches(1.0)
sub3_y = Inches(1.8)
sub3_gap = Inches(0.85)
sub3_start = Inches(0.8)

for i, label in enumerate(sub3_procs):
    sx = sub3_start + i * (sub_size + sub3_gap)
    shape = s_dfd2.shapes.add_shape(MSO_SHAPE.OVAL, sx, sub3_y, sub_size, sub_size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL_FILL
    shape.line.color.rgb = NEON_BLUE
    shape.line.width = Pt(1.5)
    add_label(s_dfd2, sx, sub3_y + Inches(0.15), sub_size, Inches(0.7), label, font_size=8, color=WHITE, bold=True)
    if i < 5:
        draw_arrow_h(s_dfd2, sx + sub_size, sub3_y + sub_size / 2, sub3_gap - Inches(0.05), NEON_BLUE)

# Data stores for 3.0
draw_datastore(s_dfd2, Inches(0.6), Inches(3.0), Inches(1.8), Inches(0.4), "D2", "Resumes DB", NEON_BLUE)
draw_datastore(s_dfd2, Inches(10.5), Inches(3.0), Inches(2.0), Inches(0.4), "D3", "Analysis DB", NEON_BLUE)

# BOTTOM SECTION: Process 5.0
sec_border2 = s_dfd2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.4), Inches(4.1), Inches(12.5), Inches(2.6))
sec_border2.fill.solid()
sec_border2.fill.fore_color.rgb = RGBColor(0x0A, 0x10, 0x1E)
sec_border2.line.color.rgb = BRIGHT_GOLD
sec_border2.line.width = Pt(1.5)

add_label(s_dfd2, Inches(0.6), Inches(4.15), Inches(6), Inches(0.3),
          "PROCESS 5.0 :  ADMIN ANALYTICS & REPORT GENERATION", font_size=13, color=BRIGHT_GOLD, bold=True)

sub5_procs = ["5.1\nAggregate\nUsers", "5.2\nCount\nResumes", "5.3\nAvg ATS\n& Skills", "5.4\nRender\nCharts", "5.5\nFetch\nAnalysis", "5.6\nGenerate\n5 PDFs"]
sub5_y = Inches(4.8)

for i, label in enumerate(sub5_procs):
    sx = sub3_start + i * (sub_size + sub3_gap)
    shape = s_dfd2.shapes.add_shape(MSO_SHAPE.OVAL, sx, sub5_y, sub_size, sub_size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL_FILL
    shape.line.color.rgb = BRIGHT_GOLD
    shape.line.width = Pt(1.5)
    add_label(s_dfd2, sx, sub5_y + Inches(0.15), sub_size, Inches(0.7), label, font_size=8, color=WHITE, bold=True)
    if i < 5:
        draw_arrow_h(s_dfd2, sx + sub_size, sub5_y + sub_size / 2, sub3_gap - Inches(0.05), BRIGHT_GOLD)

# Data stores for 5.0
draw_datastore(s_dfd2, Inches(0.6), Inches(6.0), Inches(1.5), Inches(0.4), "D1", "Users DB", BRIGHT_GOLD)
draw_datastore(s_dfd2, Inches(2.5), Inches(6.0), Inches(1.8), Inches(0.4), "D2", "Resumes DB", BRIGHT_GOLD)
draw_datastore(s_dfd2, Inches(4.7), Inches(6.0), Inches(1.8), Inches(0.4), "D3", "Analysis DB", BRIGHT_GOLD)
add_label(s_dfd2, Inches(7.0), Inches(6.05), Inches(5.5), Inches(0.35),
          "Output:  5 PDF Reports (Summary | ATS | Skills Gap | Keywords | Improvements)",
          font_size=10, color=BRIGHT_GOLD, bold=True)

print("Slide 11 (DFD L2) rebuilt with traditional shapes.")


# ═══════════════════════════════════════════════
# STEP 7: RE-APPLY TRANSITIONS
# ═══════════════════════════════════════════════
# New order: 0-Title,1-Arch,2-Admin,3-AI,4-Pipeline,5-DB,
#            6-Flowchart,7-ERD,8-DFD0,9-DFD1,10-DFD2,11-Refs,
#            12-Conclusion,13-QA

trans_map = {
    0: "fade", 1: "push", 2: "fade", 3: "wipe",
    4: "push", 5: "fade", 6: "push", 7: "fade",
    8: "fade", 9: "push", 10: "wipe", 11: "push",
    12: "wipe", 13: "fade",
}

for idx, slide in enumerate(prs.slides):
    if idx not in trans_map:
        continue
    slide_elem = slide._element
    existing = slide_elem.findall('{http://schemas.openxmlformats.org/presentationml/2006/main}transition')
    for e in existing:
        slide_elem.remove(e)

    trans_elem = etree.SubElement(slide_elem,
        '{http://schemas.openxmlformats.org/presentationml/2006/main}transition')
    trans_elem.set('spd', 'med')

    t = trans_map[idx]
    if t == "fade":
        child = etree.SubElement(trans_elem, '{http://schemas.openxmlformats.org/presentationml/2006/main}fade')
        child.set('thruBlk', '0')
    elif t == "push":
        child = etree.SubElement(trans_elem, '{http://schemas.openxmlformats.org/presentationml/2006/main}push')
        child.set('dir', 'l')
    elif t == "wipe":
        child = etree.SubElement(trans_elem, '{http://schemas.openxmlformats.org/presentationml/2006/main}wipe')
        child.set('dir', 'r')

print("Transitions re-applied to all 14 slides.")


# ──────────────────────────────────────────────
# SAVE
# ──────────────────────────────────────────────
prs.save(OUTPUT_PPT)
print(f"Final PPT saved: {OUTPUT_PPT}")
print(f"Total slides: {len(prs.slides)}")
print("Slide order: Title, Arch, Admin, AI, Pipeline, DB, Flowchart, ERD, DFD0, DFD1, DFD2, Refs, Conclusion, Q&A")
