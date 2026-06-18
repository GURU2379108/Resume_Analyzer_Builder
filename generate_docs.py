from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def create_project_report():
    doc = SimpleDocTemplate("AI_Resume_Analyzer_Project_Report.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    Story = []
    
    title_style = styles['Title']
    heading_style = styles['Heading1']
    subheading_style = styles['Heading2']
    normal_style = styles['Normal']
    
    # Title
    Story.append(Paragraph("Project Report: AI Resume Analyzer & Builder", title_style))
    Story.append(Spacer(1, 12))
    
    # 1. Introduction
    Story.append(Paragraph("1. Introduction", heading_style))
    Story.append(Paragraph(
        "In the competitive job market, an optimized resume is crucial for passing Applicant Tracking Systems (ATS). "
        "This project, 'AI Resume Analyzer & Builder,' is a comprehensive web application designed to help users upload, "
        "analyze, and build ATS-friendly resumes using AI.", normal_style))
    Story.append(Spacer(1, 12))
    
    # 2. Objective
    Story.append(Paragraph("2. Objective", heading_style))
    Story.append(Paragraph(
        "The main objective is to develop a role-based, interactive, secure, and AI-driven web application using Python, Streamlit, and SQLite. "
        "It leverages the Google Gemini API to extract skills and score resumes. Crucially, it implements strict role-based access control where "
        "users can analyze and build resumes, but only administrators can view system-wide analytics and download detailed PDF reports.", normal_style))
    Story.append(Spacer(1, 12))
    
    # 3. Architecture & Modules
    Story.append(Paragraph("3. Architecture & Modules", heading_style))
    Story.append(Paragraph("<b>Role-Based Authentication:</b> Secure user and admin login with hashed passwords and distinct dashboard routing.", normal_style))
    Story.append(Paragraph("<b>Parsing Module:</b> Extracts text from uploaded PDF and DOCX documents.", normal_style))
    Story.append(Paragraph("<b>AI Analysis Module:</b> Sends text to Gemini API for ATS scoring, summary, and skill extraction.", normal_style))
    Story.append(Paragraph("<b>Admin Dashboard & Reporting:</b> Admins view charts (ATS score distribution, top skills, upload trends) and can download 5 distinct PDF reports for any user.", normal_style))
    Story.append(Paragraph("<b>Resume Builder Module:</b> A form-based tool for users to generate an ATS-friendly PDF resume.", normal_style))
    Story.append(Spacer(1, 12))
    
    # 4. AI Integration
    Story.append(Paragraph("4. AI Integration", heading_style))
    Story.append(Paragraph(
        "Google's Gemini-1.5 API was utilized to process unstructured resume text. A strict prompt forces the LLM to return "
        "a structured JSON object containing an ATS Score, summary, key skills, missing skills, and actionable recommendations. "
        "This ensures the application can deterministically display the feedback.", normal_style))
    Story.append(Spacer(1, 12))
    
    # 5. Conclusion
    Story.append(Paragraph("5. Conclusion", heading_style))
    Story.append(Paragraph(
        "The AI Resume Analyzer successfully bridges the gap between job seekers and automated HR systems. "
        "By providing actionable insights and an integrated builder, it empowers users to improve their chances of securing interviews. "
        "Future enhancements could include integration with job portals and more diverse template options.", normal_style))
    Story.append(Spacer(1, 12))
    
    doc.build(Story)
    print("Project Report PDF generated successfully!")

if __name__ == "__main__":
    create_project_report()
