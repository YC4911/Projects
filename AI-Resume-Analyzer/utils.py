import os
import docx
from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Read PDF
def read_pdf(file):
    text = ""
    pdf = PdfReader(file)
    for page in pdf.pages:
        text += page.extract_text()
    return text


# Read DOCX
def read_docx(file):
    doc = docx.Document(file)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    return "\n".join(text)


# Extract text from resumes
def extract_text(uploaded_files):
    resumes = []
    filenames = []

    for file in uploaded_files:
        if file.name.endswith(".pdf"):
            text = read_pdf(file)
        elif file.name.endswith(".docx"):
            text = read_docx(file)
        else:
            continue

        resumes.append(text)
        filenames.append(file.name)

    return filenames, resumes


# Compute similarity
def get_similarity(job_desc, resumes):
    documents = [job_desc] + resumes

    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    return similarity