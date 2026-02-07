import sys
import spacy
import re
import os
import fitz

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("SpaCy model 'en_core_web_sm' not found. Please run 'python -m spacy download en_core_web_sm'")
    sys.exit(1)

def extract_text(file_path):
    """
    Extracts text from a file, supporting .txt and .pdf.
    """
    if not os.path.exists(file_path):
        return f"Error: File not found at {file_path}"

    _, file_extension = os.path.splitext(file_path)

    try:
        if file_extension.lower() == '.pdf':
            with fitz.open(file_path) as doc:
                text = ""
                for page in doc:
                    text += page.get_text()
                return text
        elif file_extension.lower() == '.txt':
            with open(file_path, 'r') as file:
                return file.read()
        else:
            return "Error: Unsupported file type. Only .txt and .pdf are supported."
    except Exception as e:
        return f"An error occurred: {e}"


def clean_text_spacy(text):
    """
    Cleans text using spaCy:
    - Lowercases
    - Removes punctuation
    - Removes stop words
    - Removes non-alphanumeric tokens
    - Removes extra whitespace
    """
    if not isinstance(text, str):
        return ""

    doc = nlp(text)

    cleaned_tokens = []
    for token in doc:
        if not token.is_punct and not token.is_stop and token.is_alpha:
            cleaned_tokens.append(token.lemma_.lower()) # Use lemma for better normalization

    cleaned_text = " ".join(cleaned_tokens)

    cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()

    return cleaned_text

if __name__ == '__main__':
    resume_txt_path = 'data/resumes/resume_1.txt'
    print(f"--- Processing: {resume_txt_path} ---")
    resume_text = extract_text(resume_txt_path)

    if "Error" not in resume_text:
        print("\n--- Raw Resume Text ---")
        print(resume_text)

        cleaned_resume_text = clean_text_spacy(resume_text)
        print("\n--- Cleaned Resume Text (spaCy) ---")
        print(cleaned_resume_text)
    else:
        print(resume_text)

    print("\n" + "="*50 + "\n")
    resume_pdf_path = 'data/resumes/resume_2.pdf'
    print(f"--- Processing: {resume_pdf_path} ---")
    resume_pdf_text = extract_text(resume_pdf_path)

    if "Error" not in resume_pdf_text:
        print("\n--- Raw Resume Text (from PDF) ---")
        print(resume_pdf_text)

        cleaned_resume_pdf_text = clean_text_spacy(resume_pdf_text)
        print("\n--- Cleaned Resume Text (from PDF, spaCy) ---")
        print(cleaned_resume_pdf_text)
    else:
        print(resume_pdf_text)
