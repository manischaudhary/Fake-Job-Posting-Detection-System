import streamlit as st


def render_sidebar():
    with st.sidebar:
        st.title("🛡️ Fake Job Detector")

        st.markdown("---")

        st.subheader("Project Type")
        st.write("AI + NLP + Cybersecurity")

        st.subheader("Model")
        st.write("TF-IDF + Logistic Regression")

        st.subheader("Features")
        st.write("✅ Real/Fake prediction")
        st.write("✅ Confidence score")
        st.write("✅ Risk level")
        st.write("✅ Scam keyword explanation")
        st.write("✅ Safety recommendation")

        st.markdown("---")

        st.info(
            "Tip: Never pay registration fees or share bank details for a job application."
        )