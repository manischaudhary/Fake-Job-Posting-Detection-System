SUSPICIOUS_KEYWORDS = {
    "Payment / Money Risk": [
        "registration fee",
        "processing fee",
        "application fee",
        "send money",
        "wire transfer",
        "bank details",
        "investment required",
        "easy money",
        "quick money",
        "daily payment",
    ],
    "Urgency / Pressure": [
        "urgent hiring",
        "immediate joining",
        "limited slots",
        "apply now",
        "hiring immediately",
        "start immediately",
    ],
    "Unrealistic Job Claims": [
        "no experience required",
        "earn from home",
        "work from home",
        "high salary",
        "guaranteed income",
        "make money fast",
        "flexible hours",
    ],
    "Personal Information Risk": [
        "passport details",
        "social security",
        "ssn",
        "personal information",
        "identity verification",
        "bank account",
    ],
}


def analyze_keywords(text: str) -> dict:
    """Detect suspicious scam-related keywords."""
    text = text.lower()
    results = {}

    for category, keywords in SUSPICIOUS_KEYWORDS.items():
        found_keywords = [keyword for keyword in keywords if keyword in text]

        if found_keywords:
            results[category] = found_keywords

    return results