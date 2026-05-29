import streamlit as st

from src.config import MODEL_PATH, VECTORIZER_PATH
from src.predictor import FakeJobPredictor

from src.components.layout import (
    apply_page_config,
    apply_custom_css,
    render_header,
)
from src.components.sidebar import render_sidebar

from src.pages.analyze_page import render_analyze_page
from src.pages.sample_page import render_sample_page
from src.pages.workflow_page import render_workflow_page
from src.pages.about_page import render_about_page


apply_page_config()


@st.cache_resource
def load_predictor():
    return FakeJobPredictor()


def main():
    apply_custom_css()
    render_sidebar()
    render_header()

    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        st.error("Model files not found. Please run `python train_model.py` first.")
        return

    predictor = load_predictor()

    tab1, tab2, tab3, tab4 = st.tabs(
        ["🔍 Analyze Job", "🧪 Sample Tests", "📊 Model Workflow", "ℹ️ About"]
    )

    with tab1:
        render_analyze_page(predictor)

    with tab2:
        render_sample_page(predictor)

    with tab3:
        render_workflow_page()

    with tab4:
        render_about_page()


if __name__ == "__main__":
    main()