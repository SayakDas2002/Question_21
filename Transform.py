import re
import pandas as pd
from PyPDF2 import PdfReader

def clean_text(text):
    """Clean raw resume text"""
    text = re.sub(r"http\S+|www\S+|@\S+|\n", " ", text)   # remove links, mentions
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)           # remove special chars
    text = re.sub(r"\s+", " ", text).strip()              # remove extra spaces
    return text

def transform_resume(raw_text) :
    """Transform raw text into structured fields"""
    clean = clean_text(raw_text)

    email = re.search(r"\S+@\S+", raw_text)
    phone = re.search(r"\d{10,}", raw_text)

    # Extract sections based on keywords
    experience = re.search(r"(Experience.*?)(Projects|Education|$)", raw_text, re.DOTALL | re.IGNORECASE)
    projects = re.search(r"(Projects.*?)(Experience|Education|$)", raw_text, re.DOTALL | re.IGNORECASE)
    education = re.search(r"(Education.*?)(Experience|Projects|$)", raw_text, re.DOTALL | re.IGNORECASE)

    structured = {
        "Name": raw_text.split("\n")[0].strip() if raw_text else None,  
        "Email": email.group(0) if email else None,
        "Phone": phone.group(0) if phone else None,
        "Education": education.group(1).strip().replace("\n", " ") if education else None,
        "Experience": experience.group(1).strip().replace("\n"," ")if experience else None,
        "Projects":projects.group(1).strip().replace("\n", " ")if experience else None,
        "RawText": clean
    }
    return structured 

if __name__ == "__main__":
    input_file = r"C:\Users\Ananya\OneDrive\Desktop\vs.code\my_resume.pdf"
    output_file = r"C:\Users\Ananya\OneDrive\Desktop\vs.code\Resume\resume_data.csv"

    # ✅ Extract text from PDF
    reader = PdfReader(input_file)
    raw_resume_text = ""
    for page in reader.pages:
        raw_resume_text += page.extract_text() + "\n"

    # Transform resume
    transformed = transform_resume(raw_resume_text)

    # Save structured data into CSV
    df = pd.DataFrame([transformed])
    df.to_csv(output_file, index=False)

    print(f"✅ Transformation complete. Saved to {output_file}")
