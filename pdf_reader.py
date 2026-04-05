import pdfplumber
import logging

# Suppress noisy pdfminer font warnings (harmless, caused by malformed font metadata in some PDFs)
logging.getLogger("pdfminer").setLevel(logging.ERROR)

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text