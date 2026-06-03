"""
Text Classifier using scikit-learn
------------------------------------
This is a simple sentiment classifier trained on a small dataset.
It uses TF-IDF vectorization + Naive Bayes classifier.

Run this file directly to train and test the classifier.
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


# Small training dataset — positive/negative sentiment
# In a real project you'd load this from a CSV using pandas
training_data = [
    # Positive
    ("I love this product, it works great!", "positive"),
    ("Amazing experience, highly recommend!", "positive"),
    ("This is the best thing I've bought this year", "positive"),
    ("Really happy with the quality and service", "positive"),
    ("Absolutely fantastic, will buy again", "positive"),
    ("Great value for money, love it", "positive"),
    ("Works perfectly, no complaints", "positive"),
    ("Exceeded my expectations completely", "positive"),
    ("Very satisfied with my purchase", "positive"),
    ("Brilliant product, top quality", "positive"),

    # Negative
    ("Terrible product, broke after one day", "negative"),
    ("Very disappointed, waste of money", "negative"),
    ("Horrible experience, never buying again", "negative"),
    ("Does not work as described, awful", "negative"),
    ("Poor quality, total disappointment", "negative"),
    ("Broke immediately, complete rubbish", "negative"),
    ("Very bad service and product quality", "negative"),
    ("Would not recommend to anyone", "negative"),
    ("Frustrated with this purchase", "negative"),
    ("Regret buying this, very poor", "negative"),

    # Neutral
    ("It's okay, nothing special", "neutral"),
    ("Average product, works as expected", "neutral"),
    ("Decent, not great not terrible", "neutral"),
    ("It does the job I guess", "neutral"),
    ("Nothing outstanding, just normal", "neutral"),
    ("Fair enough for the price", "neutral"),
]

texts = [item[0] for item in training_data]
labels = [item[1] for item in training_data]


def build_classifier():
    """
    Builds and trains a text classification pipeline.
    Pipeline = TF-IDF vectorizer + Multinomial Naive Bayes
    """
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
        ("clf", MultinomialNB(alpha=0.1))
    ])
    return pipeline


def evaluate_model(model, X_test, y_test):
    """Print accuracy and full classification report."""
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    print(f"\nModel Accuracy: {acc * 100:.1f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, predictions))


def predict_sentiment(model, text):
    """Given a trained model and a text string, return predicted label."""
    prediction = model.predict([text])[0]
    proba = model.predict_proba([text])[0]
    classes = model.classes_
    confidence = {str(c): round(float(p) * 100, 1) for c, p in zip(classes, proba)}
    return prediction, confidence


def main():
    print("=" * 50)
    print("     Text Classifier — Sentiment Analysis")
    print("=" * 50)

    # Split into train/test
    X_train, X_test, y_train, y_test = train_test_split(
        texts, labels, test_size=0.2, random_state=42
    )

    # Build and train
    model = build_classifier()
    model.fit(X_train, y_train)
    print("\nModel trained successfully!")

    # Evaluate
    evaluate_model(model, X_test, y_test)

    # Interactive prediction loop
    print("\n--- Try the Classifier ---")
    print("Type a sentence to classify its sentiment (or 'quit' to exit)\n")

    while True:
        user_text = input("Enter text: ").strip()
        if user_text.lower() in ["quit", "exit", "q"]:
            break
        if not user_text:
            continue

        label, confidence = predict_sentiment(model, user_text)
        print(f"  Predicted: {label.upper()}")
        print(f"  Confidence: {confidence}\n")


if __name__ == "__main__":
    main()
