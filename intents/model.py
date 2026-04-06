import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Load training data
with open("intents/data.json","r") as f:
    data = json.load(f)

texts = []
labels = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        texts.append(pattern.lower())
        labels.append(intent["tag"])

# Train vectorizer + model
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)
model = MultinomialNB()
model.fit(X, labels)

# Save for future
joblib.dump(vectorizer,"intents/vectorizer.joblib")
joblib.dump(model,"intents/model.joblib")

def predict_intent(command):
    X_test = vectorizer.transform([command])
    return model.predict(X_test)[0]