import streamlit as st


def render_about_page():
    st.subheader("ℹ️ About This Project")

    st.write(
        """
This project combines Artificial Intelligence, Natural Language Processing,
Machine Learning, and Cybersecurity to detect fake or scam job postings.

It is designed as an end-to-end portfolio project with model training,
prediction logic, explainability, and an interactive dashboard.
"""
    )

    st.subheader("Tech Stack")
    st.write(
        "Python, Pandas, Scikit-learn, TF-IDF, Logistic Regression, Streamlit, Plotly, Joblib"
    )

    st.subheader("Use Case")
    st.write(
        "This system can help job seekers identify suspicious job postings before sharing personal information or applying."
    )