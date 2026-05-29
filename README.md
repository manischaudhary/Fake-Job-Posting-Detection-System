# AI-Based Fake Job Posting Detection System

## Overview

This project is an AI-powered fake job posting detection system that uses Natural Language Processing and Machine Learning to classify job postings as real or fraudulent.

The project combines AI, NLP, and cybersecurity to identify suspicious job descriptions and scam-related keywords.

## Features

- Real vs fake job posting prediction
- NLP text preprocessing
- TF-IDF feature extraction
- Logistic Regression classification model
- Confidence score
- Risk level detection
- Suspicious keyword explanation
- Interactive Streamlit dashboard
- Professional modular Python structure
- Jupyter Notebook for EDA and model experimentation

## Project Workflow

```text
Raw Job Posting
        ↓
Text Collection
        ↓
NLP Preprocessing
(Text Cleaning, Lowercasing,
Removing URLs & Special Characters)
        ↓
Feature Engineering
(TF-IDF Vectorization)
        ↓
Machine Learning Classification
(Logistic Regression Model)
        ↓
Fraud Detection
(Real vs Fake Prediction)
        ↓
Confidence Score Generation
        ↓
Risk Level Assessment
(Low / Medium / High)
        ↓
Suspicious Keyword Analysis
        ↓
Final Recommendation
```


## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Streamlit
- Plotly
- Joblib
- NLP
- Cybersecurity

## Project Structure

```text
AI-Based-Fake-Job-Posting-Detection-System/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── dataset/
│   └── fake_job_postings.csv
│
├── models/
│   ├── fake_job_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
│   └── fake_job_detection_analysis.ipynb
│
├── screenshots/
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── preprocessing.py
    ├── keywords.py
    └── predictor.py