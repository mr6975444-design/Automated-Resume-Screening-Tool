
import streamlit as st
import pandas as pd
import tempfile
from pathlib import Path

from src.extractor import extract_text
from src.cleaner import clean_text
from src.matcher import calculate_similarity, find_matching_skills
from src.ranker import calculate_final_score, rank_candidates

st.set_page_config(
    page_title="Resume Screening Tool",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Automated Resume Screening Tool")
st.write("Upload resumes and compare them with a job description.")

st.info(
    "Educational prototype only. Scores are experimental indicators, "
    "not hiring recommendations."
)

job_description = st.text_area(
    "Enter Job Description",
    height=180,
    placeholder="Paste the job description here..."
)

skills_input = st.text_input(
    "Required Skills (comma-separated)",
    placeholder="Python, SQL, Pandas, Excel"
)

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF, DOCX or TXT)",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if st.button("Screen Resumes", type="primary"):
    if not job_description.strip():
        st.error("Please enter a job description.")
    elif not skills_input.strip():
        st.error("Please enter the required skills.")
    elif not uploaded_files:
        st.error("Please upload at least one resume.")
    else:
        required_skills = [
            skill.strip()
            for skill in skills_input.split(",")
            if skill.strip()
        ]

        candidates = []

        with st.spinner("Processing resumes..."):
            for uploaded_file in uploaded_files:
                suffix = Path(uploaded_file.name).suffix

                try:
                    with tempfile.NamedTemporaryFile(
                        suffix=suffix
                    ) as temp_file:
                        temp_file.write(uploaded_file.getvalue())
                        temp_file.flush()

                        resume_text = extract_text(
                            Path(temp_file.name)
                        )

                    cleaned_resume = clean_text(resume_text)
                    cleaned_job = clean_text(job_description)

                    similarity = calculate_similarity(
                        cleaned_resume, cleaned_job
                    )

                    matching, missing = find_matching_skills(
                        cleaned_resume, required_skills
                    )

                    final_score, coverage = calculate_final_score(
                        similarity, matching, required_skills
                    )

                    candidates.append({
                        "filename": uploaded_file.name,
                        "similarity": similarity,
                        "skill_coverage": coverage,
                        "final_score": final_score,
                        "matching_skills": ", ".join(matching),
                        "missing_skills": ", ".join(missing)
                    })

                except Exception as error:
                    st.warning(
                        f"Could not process {uploaded_file.name}: {error}"
                    )

        if candidates:
            ranked = rank_candidates(candidates)

            st.success("Resume processing completed!")

            results = pd.DataFrame(ranked)
            results.insert(
                0, "rank", range(1, len(results) + 1)
            )

            st.subheader("Screening Results")
            st.dataframe(results, use_container_width=True)

            st.download_button(
                "Download Results as CSV",
                data=results.to_csv(index=False),
                file_name="resume_screening_results.csv",
                mime="text/csv"
            )

            st.caption(
                "These scores reflect text similarity and simple "
                "keyword matching. They do not measure a person's "
                "ability or suitability for a job."
            )
