import streamlit as st

from src.components.results import render_prediction_result


def render_sample_page(predictor):
    st.subheader("🧪 Sample Job Posting Tests")

    sample_fake = """
Urgent hiring work from home job. No experience required.
Earn easy money daily. You need to pay a small registration fee
and send your bank details for verification.
"""

    sample_real = """
We are hiring a Data Analyst to support business reporting and data-driven decision making.
The candidate should have experience with SQL, Python, Excel, dashboard creation,
and basic statistical analysis. Responsibilities include cleaning datasets,
building reports, and communicating insights to stakeholders.
"""

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Fake Job Example")
        st.code(sample_fake)
        if st.button("Analyze Fake Example", use_container_width=True):
            result = predictor.predict(sample_fake)
            render_prediction_result(result)

    with col2:
        st.markdown("### Real Job Example")
        st.code(sample_real)
        if st.button("Analyze Real Example", use_container_width=True):
            result = predictor.predict(sample_real)
            render_prediction_result(result)