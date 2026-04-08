import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
df = pd.read_csv("emails.csv")

X = df["text"]
y = df["label"]

# Vectorizer
vectorizer = TfidfVectorizer(stop_words='english')
X_vec = vectorizer.fit_transform(X)

# Model


model = MultinomialNB()
model.fit(X_vec, y)

# Prediction function
def predict_email(text):
    rule = rule_boost(text)
    if rule:
        return rule, 0.95, []

    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)[0]
    probs = model.predict_proba(text_vec)[0]
    confidence = max(probs)

    return prediction, confidence, probs

# Get keywords (reason)
def get_keywords(text):
    text_vec = vectorizer.transform([text])
    feature_names = vectorizer.get_feature_names_out()
    sorted_indices = np.argsort(text_vec.toarray()[0])[::-1]
    top_words = [feature_names[i] for i in sorted_indices[:3]]
    return top_words

# Priority detection
priority_words = ["urgent", "meeting", "deadline", "asap"]

def detect_priority(text):
    for word in priority_words:
        if word in text.lower():
            return "High Priority"
    return "Normal"

def rule_boost(text):
    text = text.lower()

    if "discount" in text or "offer" in text:
        return "promotions"
    if "meeting" in text or "deadline" in text:
        return "work"
    if "win" in text or "prize" in text:
        return "spam"
    if "linkedin" in text or "instagram" in text:
        return "social"
    
    return None