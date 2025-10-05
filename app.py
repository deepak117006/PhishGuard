# app.py
from flask import Flask, request, jsonify
import joblib
import os
from feature_extractor import extract_features_from_url
from flask_cors import CORS

MODEL_PATH = "phish_model.pkl"

app = Flask(__name__)
CORS(app)

# load model
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file {MODEL_PATH} not found. Run phish_model.py first.")
model = joblib.load(MODEL_PATH)
print("Model loaded.")

@app.route("/check", methods=["POST"])
def check_url():
    """
    Expects JSON: { "url": "http://example.com/path" }
    Returns: { "status": "phishing" | "safe", "score": <optional> }
    """
    data = request.get_json() or {}
    url = data.get("url", "")
    if not url:
        return jsonify({"error": "No url provided"}), 400

    # extract features
    features = extract_features_from_url(url)
    # Model expects same feature ordering / columns used in training.
    # Convert features to DataFrame-like 2D array in the same column order.
    import pandas as pd
    X = pd.DataFrame([features])

    # Predict
    pred = model.predict(X)[0]
    try:
        # if model supports predict_proba
        score = float(model.predict_proba(X).max())
    except Exception:
        score = None

    status = "phishing" if int(pred) == 1 else "safe"
    return jsonify({"status": status, "score": score, "features": features})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
