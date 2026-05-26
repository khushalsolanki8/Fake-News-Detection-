from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Load trained model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Same preprocessing as training
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'\W', ' ', text)
    return text

@app.route("/")
def home():
    return "Backend is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    # Preprocess text
    text = clean_text(data["text"])

    # Vectorize
    vector = vectorizer.transform([text])

    # Probability prediction
    proba = model.predict_proba(vector)[0]
    fake_prob = proba[0]   # label 0 = FAKE
    real_prob = proba[1]   # label 1 = REAL

    # 🔥 Threshold logic (balanced)
    # REAL only if confidence is strong
    if real_prob >= 0.6:
        result = "REAL NEWS"
    else:
        result = "FAKE NEWS"

    return jsonify({
        "prediction": result,
        "real_probability": round(real_prob, 2),
        "fake_probability": round(fake_prob, 2)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
