import streamlit as st

from src.components.charts import create_gauge_chart, create_probability_chart


def show_risk_box(risk_level: str):
    if risk_level == "High Risk":
        st.markdown(
            '<div class="risk-high">🚨 High Risk: This job posting looks suspicious. Verify carefully before applying.</div>',
            unsafe_allow_html=True,
        )
    elif risk_level == "Medium Risk":
        st.markdown(
            '<div class="risk-medium">⚠️ Medium Risk: Some suspicious indicators were found.</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="risk-low">✅ Low Risk: No strong scam indicators detected.</div>',
            unsafe_allow_html=True,
        )


def show_keyword_analysis(keyword_analysis: dict):
    if not keyword_analysis:
        st.success("No major suspicious keywords were detected.")
        return

    for category, keywords in keyword_analysis.items():
        with st.expander(f"🔎 {category}", expanded=True):
            for keyword in keywords:
                st.warning(f"Suspicious keyword found: `{keyword}`")


def show_recommendation(risk_level: str):
    st.subheader("Recommended Action")

    if risk_level == "High Risk":
        st.error(
            "Avoid sharing payment, bank details, SSN, passport details, or personal documents. "
            "Verify the company through its official website."
        )
    elif risk_level == "Medium Risk":
        st.warning(
            "Review carefully. Check recruiter email, company website, job details, and online company presence."
        )
    else:
        st.success(
            "This posting appears lower risk, but still verify the company and recruiter before applying."
        )


def render_prediction_result(result: dict):
    st.divider()
    st.subheader("Analysis Result")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Prediction", result["prediction"])
    col2.metric("Risk Level", result["risk_level"])
    col3.metric("Fake Confidence", f'{result["fake_probability"]}%')
    col4.metric("Real Confidence", f'{result["real_probability"]}%')

    show_risk_box(result["risk_level"])

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.plotly_chart(
            create_gauge_chart(result["fake_probability"]),
            use_container_width=True,
        )

    with chart_col2:
        st.plotly_chart(
            create_probability_chart(
                result["real_probability"],
                result["fake_probability"],
            ),
            use_container_width=True,
        )

    st.subheader("Suspicious Keyword Explanation")
    show_keyword_analysis(result["keyword_analysis"])

    show_recommendation(result["risk_level"])