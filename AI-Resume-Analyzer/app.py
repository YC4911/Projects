import streamlit as st
import pandas as pd
from utils import extract_text, get_similarity

st.set_page_config(page_title="AI Resume Analyzer")

st.title("📄 AI Resume Analyzer")
st.write("Upload resumes and compare them with job description")

# Job description input
job_desc = st.text_area("Enter Job Description")

# Upload resumes
uploaded_files = st.file_uploader(
    "Upload Resumes (PDF/DOCX)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

if st.button("Analyze"):
    if job_desc and uploaded_files:

        filenames, resumes = extract_text(uploaded_files)

        scores = get_similarity(job_desc, resumes)

        # ✅ Create DataFrame
        results = pd.DataFrame({
            "Resume": filenames,
            "Score (%)": (scores * 100).round(2)
        })

        # ✅ FIX: Use correct column name
        results = results.sort_values(by="Score (%)", ascending=False)

        st.subheader("📊 Results")
        st.dataframe(results)

    else:
        st.warning("Please upload resumes and enter job description")