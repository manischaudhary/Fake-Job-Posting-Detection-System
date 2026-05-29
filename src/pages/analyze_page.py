import streamlit as st

from src.components.results import render_prediction_result


def render_analyze_page(predictor):
    st.subheader("🔍 Analyze Job Posting")

    left_col, right_col = st.columns([1.3, 1])

    with left_col:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)

        job_title = st.text_input("Job Title", placeholder="Example: Data Analyst")
        company_name = st.text_input("Company Name", placeholder="Example: ABC Technologies")
        location = st.text_input("Location", placeholder="Example: New York, NY")

        job_description = st.text_area(
            "Job Description",
            height=280,
            placeholder="Paste the full job posting here...",
        )

        analyze_button = st.button(
            "🚀 Analyze Job Posting",
            use_container_width=True,
            type="primary",
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with right_col:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Quick Safety Checklist")
        st.write("✅ Official company website exists")
        st.write("✅ Recruiter email uses company domain")
        st.write("✅ No payment or registration fee")
        st.write("✅ No request for bank details")
        st.write("✅ Job description is specific")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Common Scam Signals")
        st.write("🚩 Urgent hiring")
        st.write("🚩 Easy money")
        st.write("🚩 Registration fee")
        st.write("🚩 Bank details required")
        st.write("🚩 No experience required")
        st.markdown("</div>", unsafe_allow_html=True)

    if analyze_button:
        if not job_description.strip():
            st.warning("Please paste a job description first.")
            return

        full_text = f"{job_title} {company_name} {location} {job_description}"
        result = predictor.predict(full_text)
        render_prediction_result(result)