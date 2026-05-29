import joblib

from src.config import MODEL_PATH, VECTORIZER_PATH
from src.preprocessing import clean_text
from src.keywords import analyze_keywords


class FakeJobPredictor:
    """Fake job posting prediction service."""

    def __init__(self):
        self.model = joblib.load(MODEL_PATH)
        self.vectorizer = joblib.load(VECTORIZER_PATH)

    def predict(self, text: str) -> dict:
        cleaned_text = clean_text(text)
        vectorized_text = self.vectorizer.transform([cleaned_text])

        prediction = int(self.model.predict(vectorized_text)[0])
        probability = self.model.predict_proba(vectorized_text)[0]

        real_probability = round(probability[0] * 100, 2)
        fake_probability = round(probability[1] * 100, 2)

        keyword_analysis = analyze_keywords(text)
        risk_level = self._calculate_risk_level(fake_probability, keyword_analysis)

        return {
            "prediction": "Fake / Scam Job Posting" if prediction == 1 else "Real Job Posting",
            "prediction_label": prediction,
            "real_probability": real_probability,
            "fake_probability": fake_probability,
            "risk_level": risk_level,
            "keyword_analysis": keyword_analysis,
        }

    @staticmethod
    def _calculate_risk_level(fake_probability: float, keyword_analysis: dict) -> str:
        keyword_count = sum(len(words) for words in keyword_analysis.values())

        if fake_probability >= 75 or keyword_count >= 5:
            return "High Risk"
        if fake_probability >= 45 or keyword_count >= 2:
            return "Medium Risk"
        return "Low Risk"