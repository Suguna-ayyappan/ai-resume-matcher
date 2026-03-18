import streamlit as st
from jobs import jobs
from vector_store import store_data, search
import PyPDF2

st.title("AI Resume Matcher")

# store jobs
store_data(jobs)

# initialize variable
resume_text = ""

# upload file
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

# extract text
if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    for page in pdf_reader.pages:
        resume_text += page.extract_text()
    
    st.success("Resume uploaded successfully!")

# button
if st.button("Find Jobs"):
    if resume_text:
        results = search(resume_text)

        st.subheader("Top Matches:")
        for job, score in results:
            st.write(f"**Role:** {job['title']}")
            st.write(f"**Skills:** {job['skills']}")
            st.write(f"**Location:** {job['location']}")
            st.write(f"**Vacancies:** {job['vacancy']}")
            st.write(f"**Match Score:** {score:.2f}")
            st.markdown("---")
    else:
        st.warning("Please upload your resume first.")