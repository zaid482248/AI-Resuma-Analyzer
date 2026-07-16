import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from utils.pdf_reader import extract_text_from_pdf
from utils.clean import clean_text
from backend.analyzer import calculate_final_ats_score, generate_analysis

st.title("AI Resume Analyzer")

resume_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
jd_input = st.text_area("Paste Job Description")

if st.button("Analyze"):
    if resume_file and jd_input:
        with st.spinner("Analyzing..."):
            resume_text = clean_text(extract_text_from_pdf(resume_file))
            jd_text = clean_text(jd_input)

            score_data = calculate_final_ats_score(resume_text, jd_text)

            st.subheader(f"ATS Score: {score_data['final_ats_score']}%")
            st.write(f"Semantic Match: {score_data['semantic_score']}%")
            st.write(f"Mandatory Skills Match: {score_data['skill_result']['mandatory_score']}%")
            st.write(f"Nice-to-Have Skills Match: {score_data['skill_result']['nice_score']}%")

            st.write("### Missing Mandatory Skills")
            st.write(score_data['skill_result']['missing_mandatory'])

            st.write("### Missing Nice-to-Have Skills")
            st.write(score_data['skill_result']['missing_nice'])

            analysis = generate_analysis(resume_text, jd_text, score_data)
            st.markdown(analysis)
    else:
        st.warning("Please upload resume and paste job description.")