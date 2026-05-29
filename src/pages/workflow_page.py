import streamlit as st


def render_workflow_page():
    st.subheader("📊 Project Workflow")

    st.code(
        """
Raw Job Posting
        ↓
Text Collection
        ↓
NLP Preprocessing
        ↓
TF-IDF Feature Extraction
        ↓
Machine Learning Classification
        ↓
Real vs Fake Prediction
        ↓
Risk Level Assessment
        ↓
Suspicious Keyword Explanation
        ↓
Safety Recommendation
"""
    )

    st.subheader("Model Components")
    st.write("- Text Cleaning")
    st.write("- TF-IDF Vectorization")
    st.write("- Logistic Regression Classifier")
    st.write("- Keyword-Based Scam Signal Detection")
    st.write("- Streamlit Interactive Dashboard")