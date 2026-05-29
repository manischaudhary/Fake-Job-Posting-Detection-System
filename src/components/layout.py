from pathlib import Path
import streamlit as st


def apply_page_config():
    st.set_page_config(
        page_title="Fake Job Detection",
        page_icon="🛡️",
        layout="wide",
    )


def apply_custom_css():
    css_path = Path("assets/style.css")

    with open(css_path) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True,
        )


def render_header():
    st.markdown(
        """
        <div class="main-title">
            🛡️ AI-Based Fake Job Posting Detection System
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="subtitle">
            NLP + Machine Learning dashboard for detecting fake or scam job postings.
        </div>
        """,
        unsafe_allow_html=True,
    )