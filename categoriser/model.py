# Imports
import joblib

from pathlib import Path

from categoriser.data import load_data
from categoriser.config import MODEL_FILE, TRAINING_FILE

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


# Functions
def train_model(training_df):
    """Trains and returns the transaction categorisation pipeline"""

    X = training_df["DESCRIPTION"]
    y = training_df["CATEGORY"]

    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1,1))),
        ("classifier", MultinomialNB())
    ])
    return model.fit(X, y)


def save_model(model, filepath):
    """Saves the trained model pipeline"""
    joblib.dump(model, filepath)


def load_model(filepath):
    """Loads the trained model pipeline"""
    return joblib.load(filepath)


def get_model():
    """Gets the trained model"""

    # Checks if trained models exists
    if Path(MODEL_FILE).exists():
        model = load_model(MODEL_FILE)
    else:
        df = load_data("../data/transactions.xlsx")
        model = train_model(df)
        save_model(model, MODEL_FILE)

    return model


# Variables
training_df = load_data(TRAINING_FILE)
model = train_model(training_df)