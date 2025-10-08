from pypdf import PdfReader


"""# **PDF Parsing Utility Function**"""

def parse_pdf(file_path: str) -> str:
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text if text else "No text content found in PDF"
    except Exception as e:
        return f"Error parsing PDF: {e}"
