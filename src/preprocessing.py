import re
import pandas as pd


def clean_text(text: str) -> str:
    """Clean text data for NLP model."""
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def combine_text_columns(row: pd.Series) -> str:
    """Combine important job posting fields into one text field."""
    columns = [
        "title",
        "location",
        "department",
        "company_profile",
        "description",
        "requirements",
        "benefits",
        "employment_type",
        "required_experience",
        "required_education",
        "industry",
        "function",
    ]

    return " ".join(str(row.get(col, "")) for col in columns)