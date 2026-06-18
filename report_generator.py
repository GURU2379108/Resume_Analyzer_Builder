from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io
from datetime import datetime

def create_report(title, sections):
    """
    Generic function to create a PDF report.
    sections is a list of tuples: (Heading, Content)
    Content can be string or list of strings.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    styles = getSampleStyleSheet()
    title_style = styles['Title']
    heading_style = styles['Heading2']
    normal_style = styles['Normal']
    
    Story = []
    
    # Title
    Story.append(Paragraph(title, title_style))
    Story.append(Spacer(1, 12))
    
    # Date
    date_str = f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    Story.append(Paragraph(date_str, normal_style))
    Story.append(Spacer(1, 24))
    
    for heading, content in sections:
        Story.append(Paragraph(heading, heading_style))
        Story.append(Spacer(1, 6))
        
        if isinstance(content, list):
            for item in content:
                # Add bullet points
                bullet = f"• {item}"
                Story.append(Paragraph(bullet, normal_style))
                Story.append(Spacer(1, 3))
        else:
            Story.append(Paragraph(str(content), normal_style))
        
        Story.append(Spacer(1, 12))
        
    doc.build(Story)
    buffer.seek(0)
    return buffer

def generate_resume_pdf(data):
    """Generate a clean ATS-friendly resume from builder data."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=72)
    
    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        'Name', parent=styles['Heading1'], fontSize=24, spaceAfter=6, alignment=1 # Center aligned
    )
    heading_style = ParagraphStyle(
        'Heading', parent=styles['Heading2'], fontSize=14, spaceBefore=12, spaceAfter=6,
        textColor=colors.HexColor('#2c3e50')
    )
    normal_style = styles['Normal']
    
    Story = []
    
    # Header: Name & Contact
    Story.append(Paragraph(f"<b>{data['name']}</b>", name_style))
    contact_info = f"{data['email']} | {data['phone']} | {data['linkedin']}"
    Story.append(Paragraph(contact_info, ParagraphStyle('Contact', parent=normal_style, alignment=1)))
    Story.append(Spacer(1, 24))
    
    # Summary
    if data.get('summary'):
        Story.append(Paragraph("<b>Professional Summary</b>", heading_style))
        Story.append(Paragraph(data['summary'], normal_style))
        Story.append(Spacer(1, 12))
        
    # Skills
    if data.get('skills'):
        Story.append(Paragraph("<b>Skills</b>", heading_style))
        Story.append(Paragraph(data['skills'], normal_style))
        Story.append(Spacer(1, 12))
        
    # Experience
    if data.get('experience'):
        Story.append(Paragraph("<b>Professional Experience</b>", heading_style))
        for exp_line in data['experience'].split('\n'):
            if exp_line.strip():
                Story.append(Paragraph(exp_line, normal_style))
                Story.append(Spacer(1, 4))
        Story.append(Spacer(1, 12))
        
    # Projects
    if data.get('projects'):
        Story.append(Paragraph("<b>Projects</b>", heading_style))
        for proj_line in data['projects'].split('\n'):
            if proj_line.strip():
                Story.append(Paragraph(proj_line, normal_style))
                Story.append(Spacer(1, 4))
        Story.append(Spacer(1, 12))
        
    # Education
    if data.get('education'):
        Story.append(Paragraph("<b>Education</b>", heading_style))
        for edu_line in data['education'].split('\n'):
            if edu_line.strip():
                Story.append(Paragraph(edu_line, normal_style))
                Story.append(Spacer(1, 4))
                
    doc.build(Story)
    buffer.seek(0)
    return buffer
