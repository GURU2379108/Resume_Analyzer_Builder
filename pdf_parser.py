import PyPDF2
import pdfplumber
import docx
import io

def extract_text_from_pdf(file_stream):
    """Extract text from PDF using PyPDF2 as primary and pdfplumber as fallback."""
    text = ""
    try:
        pdf_reader = PyPDF2.PdfReader(file_stream)
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        print(f"PyPDF2 failed: {e}")
    
    # If text is empty or too short, try pdfplumber
    if len(text.strip()) < 50:
        try:
            file_stream.seek(0)
            with pdfplumber.open(file_stream) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"pdfplumber failed: {e}")
            
    return text.strip()

def extract_text_from_docx(file_stream):
    """Extract text from DOCX file."""
    text = ""
    try:
        doc = docx.Document(file_stream)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"DOCX parsing failed: {e}")
    return text.strip()

def extract_text(uploaded_file):
    """Main function to extract text based on file type."""
    if uploaded_file.name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif uploaded_file.name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    else:
        return ""
