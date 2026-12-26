"""Ticket analysis: category, sentiment and priority."""
from functools import lru_cache
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

DATA = Path(__file__).resolve().parents[2] / "data" / "tickets.csv"
SENTIMENT_MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"

def build_category_model():
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True),
                         LogisticRegression(C=10, max_iter=1000))

@lru_cache(maxsize=1)
def _category_model():
    df = pd.read_csv(DATA)
    return build_category_model().fit(df["text"], df["category"])

@lru_cache(maxsize=1)
def _sentiment_model():
    from transformers import pipeline   # slow import, so only when needed
    return pipeline("sentiment-analysis", model=SENTIMENT_MODEL)

def priority_for(category, sentiment):
    if sentiment == "negative":
        return "high" if category in ("billing", "technical") else "medium"
    return "low"

def analyze_ticket(text):
    category = str(_category_model().predict([text])[0])
    sentiment = _sentiment_model()(text, truncation=True)[0]["label"].lower()
    return {"category": category, "sentiment": sentiment,
            "priority": priority_for(category, sentiment)}
