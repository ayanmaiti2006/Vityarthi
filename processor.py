import spacy
from spacy.cli import download
import fitz  # PyMuPDF
import re

# Safely load or download the NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model... this might take a minute.")
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(pdf_file):
    """Extracts text from an uploaded PDF file safely."""
    text = ""
    with fitz.open(stream=pdf_file.read(), filetype="pdf") as doc:
        for page in doc:
            page_text = page.get_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_contact_info(text):
    """Uses Regex to find email and phone numbers."""
    email = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    phone = re.findall(r'[\+\d]?[\d\-\s\(]{10,}\d', text)
    return {
        "email": email[0] if email else "Not found",
        "phone": phone[0] if phone else "Not found"
    }

def analyze_resume(text, skills_db):
    """Matches text against skills and extracts entities."""
    doc = nlp(text)
    text_lower = text.lower()
    
    # Simple keyword matching for skills
    found_skills = [skill for skill in skills_db if skill.lower() in text_lower]
    
    # Extract Names or Organizations using NLP
    entities = {"Persons": [], "Organizations": []}
    for ent in doc.ents:
        if ent.label_ == "PERSON" and len(ent.text) < 30: # Prevent capturing whole sentences
            entities["Persons"].append(ent.text.strip())
        elif ent.label_ == "ORG":
            entities["Organizations"].append(ent.text.strip())

    score = min(100, len(found_skills) * 10) # Simple scoring logic
    
    return {
        "skills": sorted(list(set(found_skills))),
        "entities": entities,
        "score": score
    }