from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_ppt():
    prs = Presentation()

    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Role-Based AI Resume Analyzer"
    subtitle.text = "A Streamlit-based Web Application\nPowered by Google Gemini AI\nWith Admin Dashboard & Reporting"

    # Slide 2: Problem
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "The Problem"
    content = slide.placeholders[1]
    content.text = (
        "• Job seekers struggle to optimize their resumes for ATS (Applicant Tracking Systems).\n"
        "• Generic resumes get rejected before human review.\n"
        "• Lack of immediate feedback on missing skills and keyword optimization.\n"
        "• Building a well-formatted ATS-friendly resume is time-consuming."
    )

    # Slide 3: Objective
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Objective"
    content = slide.placeholders[1]
    content.text = (
        "• Develop an AI-powered web application using Python, Streamlit, and SQLite.\n"
        "• Allow users to upload and parse resumes (PDF/DOCX).\n"
        "• Analyze resumes using Gemini API for ATS insights.\n"
        "• Provide a built-in Resume Builder to generate professional, exportable reports."
    )

    # Slide 4: Workflow
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Workflow & Roles"
    content = slide.placeholders[1]
    content.text = (
        "1. Role-Based Login (User vs Admin)\n"
        "2. USER: Uploads Resume & Extracts Text\n"
        "3. USER: Analyzes via Gemini API (View Only)\n"
        "4. USER: Resume Builder -> Exports formatted PDF\n"
        "5. ADMIN: Views System Analytics (Charts)\n"
        "6. ADMIN: Downloads 5 Actionable Reports for Any User"
    )

    # Slide 5: AI Integration
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "AI Integration (Gemini API)"
    content = slide.placeholders[1]
    content.text = (
        "• Employs Google's Gemini-1.5-pro model.\n"
        "• Uses advanced prompt engineering to evaluate resumes.\n"
        "• Returns structured JSON with ATS score, summaries, identified skills, and actionable improvement recommendations."
    )

    # Slide 6: Features
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Features"
    content = slide.placeholders[1]
    content.text = (
        "• Strict Role-Based Access Control (RBAC)\n"
        "• Multi-format parsing (PDF, DOCX)\n"
        "• Admin Dashboard with Dynamic Charts (Matplotlib & Streamlit)\n"
        "• 5 Modular PDF Reports restricted to Admin\n"
        "• ATS-Friendly Resume Builder for Users\n"
        "• Centralized SQLite Storage for Analytics"
    )

    # Slide 7: Reports
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Generated Reports"
    content = slide.placeholders[1]
    content.text = (
        "1. Resume Summary Report\n"
        "2. ATS Score Report\n"
        "3. Skills Gap Analysis Report\n"
        "4. Keyword Optimization Report\n"
        "5. Improvement Suggestions Report\n\n"
        "All professionally formatted using ReportLab."
    )

    # Slide 8: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusion"
    content = slide.placeholders[1]
    content.text = (
        "• Bridged the gap between job seekers and ATS filters.\n"
        "• Delivered an end-to-end scalable application.\n"
        "• Demonstrated practical AI implementation for real-world HR tech solutions."
    )

    prs.save("AI_Resume_Analyzer_Presentation.pptx")
    print("Presentation generated successfully!")

if __name__ == "__main__":
    create_ppt()
