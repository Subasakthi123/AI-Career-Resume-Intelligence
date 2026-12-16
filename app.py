
import streamlit as st
from pathlib import Path
from io import BytesIO
import pandas as pd

from src.resume_parser import extract_text_from_pdf
from src.skill_extractor import extract_skills
from src.job_matcher import match_resume_to_job
from src.resume_scorer import calculate_resume_score
from src.ai_recommender import generate_recommendations


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Career & Resume Intelligence Platform",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Professional UI Styles
css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


# Eligibility threshold
ELIGIBILITY_THRESHOLD = 75


# --------------------------------------------------
# HELPER FUNCTION — SKILLS DISPLAY
# --------------------------------------------------

def render_skills_grid(detected_skills: dict, theme: str = "default"):

    if not detected_skills:
        st.write("*No skills identified in this section.*")
        return

    if theme == "success":
        bg_color = "#1e3a2f"
        text_color = "#52c41a"
        border_color = "#27523f"

    elif theme == "danger":
        bg_color = "#3e2626"
        text_color = "#ff4d4f"
        border_color = "#5c3030"

    else:
        bg_color = "#2e3b4e"
        text_color = "#ffffff"
        border_color = "#4a5d78"

    for category, skills_list in detected_skills.items():

        st.markdown(
            f"##### **{category}** ({len(skills_list)})"
        )

        skills_html = "".join([
            f'<span style="'
            f'background-color: {bg_color};'
            f'color: {text_color};'
            f'padding: 5px 12px;'
            f'margin: 4px;'
            f'border-radius: 20px;'
            f'display: inline-block;'
            f'font-size: 13px;'
            f'font-weight: 500;'
            f'border: 1px solid {border_color};'
            f'">{skill}</span>'
            for skill in skills_list
        ])

        st.markdown(skills_html, unsafe_allow_html=True)
        st.write("")


# --------------------------------------------------
# HELPER FUNCTION — RESUME ANALYSIS
# --------------------------------------------------

def analyze_resume(resume_text, job_desc):

    resume_skills = extract_skills(resume_text)
    detected_job_skills = extract_skills(job_desc)

    match_result = match_resume_to_job(
        resume_skills,
        detected_job_skills
    )

    score_result = calculate_resume_score(
        resume_text,
        resume_skills,
        detected_job_skills,
        match_result
    )

    recs = generate_recommendations(
        resume_text,
        resume_skills,
        detected_job_skills,
        match_result,
        score_result
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": detected_job_skills,
        "match_result": match_result,
        "score_result": score_result,
        "recommendations": recs
    }


# --------------------------------------------------
# HELPER FUNCTION — ELIGIBILITY STATUS
# --------------------------------------------------

def get_eligibility_status(score):

    if score >= ELIGIBILITY_THRESHOLD:
        return "Eligible"

    return "Not Eligible"


# --------------------------------------------------
# INDIVIDUAL ANALYSIS
# --------------------------------------------------

def individual_analysis():

    st.markdown("---")

    input_col1, input_col2 = st.columns([1, 1])

    if "extracted_resume_text" not in st.session_state:
        st.session_state.extracted_resume_text = ""

    if "resume_skills" not in st.session_state:
        st.session_state.resume_skills = {}

    with input_col1:

        st.subheader("Section 1 — Upload Resume")

        uploaded_file = st.file_uploader(
            "Choose a PDF resume file",
            type=["pdf"],
            help="Only PDF files are supported at this stage.",
            key="resume_uploader"
        )

        if uploaded_file is not None:

            with st.spinner("Extracting text from PDF..."):

                uploaded_file.seek(0)

                extracted_text = extract_text_from_pdf(uploaded_file)

                st.session_state.extracted_resume_text = extracted_text

            if st.session_state.extracted_resume_text:

                st.success(
                    "Successfully extracted text from the PDF resume!"
                )

                detected_skills = extract_skills(
                    st.session_state.extracted_resume_text
                )

                st.session_state.resume_skills = detected_skills

                with st.expander(
                    "Show Extracted Resume Text",
                    expanded=False
                ):

                    st.text_area(
                        label="Raw Resume Text",
                        value=st.session_state.extracted_resume_text,
                        height=200,
                        disabled=True,
                        label_visibility="collapsed"
                    )

            else:

                st.session_state.resume_skills = {}

                st.error(
                    "Could not extract text from the PDF. "
                    "The file may be empty, scanned (image-only), "
                    "or corrupted."
                )

        else:

            st.session_state.extracted_resume_text = ""
            st.session_state.resume_skills = {}

    with input_col2:

        st.subheader("Section 2 — Target Job Description")

        job_desc = st.text_area(
            "Paste target job description here to compare",
            height=265,
            placeholder=(
                "We are looking for a Software Engineer with strong "
                "experience in Python, SQL, and Machine Learning. "
                "The ideal candidate has worked with AWS, Git, and Docker..."
            ),
            key="job_desc_input"
        )

    # Check whether both inputs are available
    has_resume = bool(st.session_state.extracted_resume_text)
    has_job = bool(job_desc.strip())
    st.markdown("---")

    analyze_button = st.button(
        " Analyze Resume",
        type="primary",
        use_container_width=True
    )

    if analyze_button and has_resume and has_job:

        results = analyze_resume(
            st.session_state.extracted_resume_text,
            job_desc
        )

        resume_skills = results["resume_skills"]
        detected_job_skills = results["job_skills"]
        match_result = results["match_result"]
        score_result = results["score_result"]
        recs = results["recommendations"]

        st.markdown("---")

        # SECTION 6 — RESUME SCORE

        st.subheader("Section 6 — Resume Analysis Score")

        score_col1, score_col2, score_col3, score_col4 = st.columns(4)

        with score_col1:

            st.metric(
                label="Overall Score",
                value=f"{score_result['overall_score']}/100"
            )

        with score_col2:

            st.metric(
                label="Job Skill Match (50% Weight)",
                value=f"{score_result['job_match_score']}%"
            )

        with score_col3:

            st.metric(
                label="Skill Coverage (25% Weight)",
                value=f"{score_result['skill_coverage_score']}%"
            )

        with score_col4:

            st.metric(
                label="Content Quality (25% Weight)",
                value=f"{score_result['content_quality_score']}%"
            )

        st.progress(
            max(0.0, min(1.0, float(score_result["overall_score"]) / 100))
        )

        # Individual Eligibility Status

        eligibility_status = get_eligibility_status(
            score_result["overall_score"]
        )

        st.subheader("Eligibility Result")

        if eligibility_status == "Eligible":

            st.success(
                f"✅ Eligible — Score: {score_result['overall_score']}/100"
            )

        else:

            st.error(
                f"❌ Not Eligible — Score: {score_result['overall_score']}/100"
            )

        st.caption(
            f"Application screening threshold: {ELIGIBILITY_THRESHOLD}/100. "
            "This is an application-defined screening result, "
            "not an official hiring decision."
        )

        sections_str = (
            ", ".join(score_result["detected_sections"])
            if score_result["detected_sections"]
            else "None"
        )

        st.markdown(
            f"**Detected Resume Sections:** *{sections_str}*"
        )

        st.caption(
            "This is an application-generated analysis score, "
            "not an official ATS or recruiter score."
        )

        st.markdown("---")

        # SECTION 5 — JOB MATCH ANALYSIS

        st.subheader("Section 5 — Job Match Analysis")

        match_col1, match_col2 = st.columns(2)

        with match_col1:

            st.markdown(
                f"##### **✅ Matching Skills** "
                f"({match_result['total_matched_skills']})"
            )

            if match_result["matching_skills"]:

                render_skills_grid(
                    match_result["matching_skills"],
                    theme="success"
                )

            else:

                st.info(
                    "No matching skills found between the resume "
                    "and the job description."
                )

        with match_col2:

            missing_count = (
                match_result["total_job_skills"]
                - match_result["total_matched_skills"]
            )

            st.markdown(
                f"##### **❌ Missing Required Skills** ({missing_count})"
            )

            if match_result["missing_skills"]:

                render_skills_grid(
                    match_result["missing_skills"],
                    theme="danger"
                )

            else:

                st.success(
                    "The resume contains all detected required skills."
                )

        st.markdown("---")

        # SECTIONS 3 & 4 — DETAILED SKILLS

        with st.expander(
            "Show Detailed Categorized Skills (Sections 3 & 4)",
            expanded=False
        ):

            skills_col1, skills_col2 = st.columns(2)

            with skills_col1:

                st.markdown("#### **Section 3 — Resume Skills**")

                if resume_skills:

                    render_skills_grid(resume_skills)

                else:

                    st.info(
                        "No predefined skills detected in the resume."
                    )

            with skills_col2:

                st.markdown("#### **Section 4 — Job Requirements**")

                if detected_job_skills:

                    render_skills_grid(detected_job_skills)

                else:

                    st.info(
                        "No predefined skills detected in the job description."
                    )

        st.markdown("---")

        # SECTION 7 — CAREER RECOMMENDATIONS

        st.subheader("Section 7 — AI Career Recommendations")

        rec_col1, rec_col2 = st.columns(2)

        with rec_col1:

            st.markdown("#### **🛠️ Skills to Acquire**")

            for item in recs["skills_to_learn"]:
                st.markdown(f"- {item}")

            st.write("")

            st.markdown("#### **🚀 Portfolio Project Ideas**")

            for item in recs["project_ideas"]:
                st.markdown(f"- {item}")

        with rec_col2:

            st.markdown("#### **📝 Resume Improvements**")

            for item in recs["resume_improvements"]:
                st.markdown(f"- {item}")

            st.write("")

            st.markdown("#### **💼 Career & Interview Preparation**")

            for item in recs["career_prep"]:
                st.markdown(f"- {item}")

        st.warning(
            "These are application-generated recommendations based on "
            "automated resume parsing and keyword matching. They are "
            "intended for guidance and self-improvement purposes only."
        )

    elif analyze_button and not has_resume:

        st.warning("Please upload a PDF resume.")

    elif analyze_button and not has_job:

        st.warning("Please enter a target job description.")

    elif not (has_resume and has_job):

        st.info(
            "Upload your resume and enter a job description, "
            "then click Analyze Resume."
        )


# --------------------------------------------------
# BULK SCREENING
# --------------------------------------------------

def bulk_screening():

    st.title("Bulk Resume Screening 📂")

    st.markdown(
        "##### Upload multiple PDF resumes and evaluate them "
        "against a common job description."
    )

    st.info(
        "Upload multiple candidate resumes together. "
        "The system will analyze each resume separately."
    )

    st.markdown("---")

    st.subheader("Section 1 — Upload Multiple Resumes")

    bulk_files = st.file_uploader(
        "Choose multiple PDF resume files",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can select multiple PDF files.",
        key="bulk_pdf_uploader"
    )

    st.subheader("Section 2 — Target Job Description")

    bulk_job_desc = st.text_area(
        "Paste the target job description",
        height=200,
        placeholder="Paste the job requirements here...",
        key="bulk_job_description"
    )

    st.caption(
        f"Eligibility threshold: {ELIGIBILITY_THRESHOLD}/100"
    )

    analyze_button = st.button(
        "Analyze All Resumes",
        type="primary",
        use_container_width=True
    )

    # PROCESS ALL UPLOADED RESUMES

    if analyze_button:

        if not bulk_files:

            st.warning("Please upload at least one PDF resume.")

        elif not bulk_job_desc.strip():

            st.warning("Please enter a target job description.")

        else:

            bulk_results = []

            progress_bar = st.progress(0)
            status_text = st.empty()

            for index, uploaded_file in enumerate(bulk_files):

                candidate_name = Path(uploaded_file.name).stem

                status_text.write(
                    f"Analyzing {candidate_name}..."
                )

                try:

                    uploaded_file.seek(0)

                    resume_text = extract_text_from_pdf(uploaded_file)

                    if not resume_text or not resume_text.strip():

                        bulk_results.append({
                            "Candidate": candidate_name,
                            "Resume File": uploaded_file.name,
                            "Overall Score": None,
                            "Job Skill Match": None,
                            "Skill Coverage": None,
                            "Content Quality": None,
                            "Status": "Needs Review",
                            "Details": None,
                            "Error": "No readable text extracted from PDF."
                        })

                    else:

                        results = analyze_resume(
                            resume_text,
                            bulk_job_desc
                        )

                        score_result = results["score_result"]

                        overall_score = float(
                            score_result["overall_score"]
                        )

                        eligibility_status = get_eligibility_status(
                            overall_score
                        )

                        bulk_results.append({
                            "Candidate": candidate_name,
                            "Resume File": uploaded_file.name,
                            "Overall Score": overall_score,
                            "Job Skill Match": score_result["job_match_score"],
                            "Skill Coverage": score_result["skill_coverage_score"],
                            "Content Quality": score_result["content_quality_score"],
                            "Status": eligibility_status,
                            "Details": results,
                            "Error": ""
                        })

                except Exception as e:

                    bulk_results.append({
                        "Candidate": candidate_name,
                        "Resume File": uploaded_file.name,
                        "Overall Score": None,
                        "Job Skill Match": None,
                        "Skill Coverage": None,
                        "Content Quality": None,
                        "Status": "Needs Review",
                        "Details": None,
                        "Error": str(e)
                    })

                progress_bar.progress(
                    (index + 1) / len(bulk_files)
                )

            st.session_state.bulk_results = bulk_results

            status_text.success(
                "Resume screening completed!"
            )

    # DISPLAY RESULTS

    if "bulk_results" in st.session_state:

        results = st.session_state.bulk_results

        if results:

            st.markdown("---")

            st.subheader("Section 3 — Screening Summary")

            total_candidates = len(results)

            eligible_count = sum(
                1 for r in results
                if r["Status"] == "Eligible"
            )

            not_eligible_count = sum(
                1 for r in results
                if r["Status"] == "Not Eligible"
            )

            review_count = sum(
                1 for r in results
                if r["Status"] == "Needs Review"
            )

            metric1, metric2, metric3, metric4 = st.columns(4)

            metric1.metric(
                "Total Resumes",
                total_candidates
            )

            metric2.metric(
                "Eligible",
                eligible_count
            )

            metric3.metric(
                "Not Eligible",
                not_eligible_count
            )

            metric4.metric(
                "Needs Review",
                review_count
            )

            st.markdown("---")

            # RANKING

            st.subheader("Section 4 — Candidate Ranking")

            valid_results = [
                r for r in results
                if r["Overall Score"] is not None
            ]

            ranked_results = sorted(
                valid_results,
                key=lambda x: x["Overall Score"],
                reverse=True
            )

            table_data = []

            for rank, candidate in enumerate(ranked_results, start=1):

                table_data.append({
                    "Rank": rank,
                    "Candidate": candidate["Candidate"],
                    "Overall Score": candidate["Overall Score"],
                    "Job Skill Match": candidate["Job Skill Match"],
                    "Skill Coverage": candidate["Skill Coverage"],
                    "Content Quality": candidate["Content Quality"],
                    "Status": candidate["Status"]
                })

            for candidate in results:

                if candidate["Status"] == "Needs Review":

                    table_data.append({
                        "Rank": "-",
                        "Candidate": candidate["Candidate"],
                        "Overall Score": "N/A",
                        "Job Skill Match": "N/A",
                        "Skill Coverage": "N/A",
                        "Content Quality": "N/A",
                        "Status": "Needs Review"
                    })

            results_df = pd.DataFrame(table_data)

            if not results_df.empty:

                st.dataframe(
                    results_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("No candidate results are available.")

            # INDIVIDUAL CANDIDATE DETAILS

            st.markdown("---")

            st.subheader("Section 5 — Individual Candidate Analysis")

            candidate_options = [
                r["Candidate"] for r in results
            ]

            selected_candidate = st.selectbox(
                "Select a candidate to view detailed analysis",
                candidate_options,
                key="bulk_candidate_select"
            )

            selected_result = next(
                (
                    r for r in results
                    if r["Candidate"] == selected_candidate
                ),
                None
            )

            if selected_result:

                st.markdown(
                    f"### Candidate: {selected_result['Candidate']}"
                )

                st.caption(
                    f"Resume file: {selected_result['Resume File']}"
                )

                if selected_result["Status"] == "Needs Review":

                    st.warning(
                        "This resume needs manual review. "
                        f"Reason: {selected_result['Error']}"
                    )

                else:

                    detail = selected_result["Details"]

                    score_result = detail["score_result"]
                    match_result = detail["match_result"]

                    detail_col1, detail_col2, detail_col3, detail_col4 = st.columns(4)

                    detail_col1.metric(
                        "Overall Score",
                        f"{score_result['overall_score']}/100"
                    )

                    detail_col2.metric(
                        "Job Skill Match",
                        f"{score_result['job_match_score']}%"
                    )

                    detail_col3.metric(
                        "Skill Coverage",
                        f"{score_result['skill_coverage_score']}%"
                    )

                    detail_col4.metric(
                        "Content Quality",
                        f"{score_result['content_quality_score']}%"
                    )

                    if selected_result["Status"] == "Eligible":

                        st.success("✅ Eligible")

                    else:

                        st.error("❌ Not Eligible")

                    st.markdown("#### Matching Skills")

                    render_skills_grid(
                        match_result["matching_skills"],
                        theme="success"
                    )

                    st.markdown("#### Missing Required Skills")

                    render_skills_grid(
                        match_result["missing_skills"],
                        theme="danger"
                    )

                    with st.expander("Show All Resume Skills"):

                        render_skills_grid(
                            detail["resume_skills"]
                        )

                    with st.expander("Show Career Recommendations"):

                        recs = detail["recommendations"]

                        st.markdown("**Skills to Acquire**")

                        for item in recs["skills_to_learn"]:
                            st.markdown(f"- {item}")

                        st.markdown("**Resume Improvements**")

                        for item in recs["resume_improvements"]:
                            st.markdown(f"- {item}")

                        st.markdown("**Portfolio Project Ideas**")

                        for item in recs["project_ideas"]:
                            st.markdown(f"- {item}")

                        st.markdown("**Career Preparation**")

                        for item in recs["career_prep"]:
                            st.markdown(f"- {item}")

            # DOWNLOAD RESULTS

            st.markdown("---")

            st.subheader("Section 6 — Download Screening Report")

            download_col1, download_col2 = st.columns(2)

            # CSV DOWNLOAD

            with download_col1:

                csv_data = results_df.to_csv(
                    index=False
                ).encode("utf-8-sig")

                st.download_button(
                    label="Download CSV Report",
                    data=csv_data,
                    file_name="bulk_resume_screening_report.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            # EXCEL DOWNLOAD

            with download_col2:

                excel_buffer = BytesIO()

                with pd.ExcelWriter(
                    excel_buffer,
                    engine="openpyxl"
                ) as writer:

                    results_df.to_excel(
                        writer,
                        index=False,
                        sheet_name="Screening Results"
                    )

                st.download_button(
                    label="Download Excel Report",
                    data=excel_buffer.getvalue(),
                    file_name="bulk_resume_screening_report.xlsx",
                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "spreadsheetml.sheet"
                    ),
                    use_container_width=True
                )

            st.caption(
                "Screening results are based on automated resume parsing "
                "and the application's scoring threshold. They are "
                "decision-support information, not final hiring decisions."
            )


# --------------------------------------------------
# MAIN APPLICATION
# --------------------------------------------------

def main():
        
    
    # SIDEBAR

    with st.sidebar:

        st.title("AI Career & Resume Intelligence")

        st.caption("Resume Analysis & Career Insights")

        with st.expander("How It Works", expanded=False):

            st.write(
                "1. **Text Extraction:** Extracts text from PDF resumes.\n\n"
                "2. **Skill Extraction:** Identifies professional skills.\n\n"
                "3. **Skill Matching:** Compares skills with job requirements.\n\n"
                "4. **Resume Scoring:** Calculates profile alignment scores.\n\n"
                "5. **Eligibility Screening:** Applies the configured score threshold.\n\n"
                "6. **Career Recommendations:** Suggests improvements and learning paths."
            )

        with st.expander("Technologies Used", expanded=False):

            st.write(
                "- Streamlit – Web Interface\n"
                "- Python – Application Logic\n"
                "- pypdf – PDF Text Extraction\n"
                "- Pandas – Screening Reports\n"
                "- OpenPyXL – Excel Export\n"
                "- JSON – Skills Database"
            )

        # MAIN HEADING

    st.title("AI Career & Resume Intelligence Platform")

    st.markdown(
        "##### Analyze your resume, compare it with a target job, "
        "identify skill gaps, and get actionable career recommendations."
    )

    st.info(
        "Upload your resume and paste a target job description "
        "to begin analysis."
    )

    # ANALYSIS MODE SELECTION

    st.markdown("### Choose Your Analysis Mode")
    analysis_mode = st.radio(
        "Select an option:",
        ["Individual Analysis", "Bulk Screening"],
        horizontal=True,
        label_visibility="collapsed"
    )

    if analysis_mode == "Bulk Screening":
        bulk_screening()

    else:

        individual_analysis()


if __name__ == "__main__":
    main()
