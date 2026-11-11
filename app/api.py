# app/api.py
from flask import Flask, request, jsonify
import tensorflow as tf
import joblib
import re
import os

MODEL_PATH = os.path.join("artifacts", "final_model.keras")
XAI_PATH = os.path.join("artifacts", "xai_tfidf_logreg.joblib")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Missing {MODEL_PATH}. Run notebooks/01_training_notebook.ipynb first to train and save the model."
    )

if not os.path.exists(XAI_PATH):
    raise FileNotFoundError(
        f"Missing {XAI_PATH}. Run notebooks/01_training_notebook.ipynb first to create the XAI baseline model."
    )

model = tf.keras.models.load_model(MODEL_PATH)
xai_model = joblib.load(XAI_PATH)

app = Flask(__name__)


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " URLTOKEN ", text)
    text = re.sub(r"\S+@\S+", " EMAILTOKEN ", text)
    text = re.sub(r"\b\d{4,}\b", " NUMTOKEN ", text)
    text = re.sub(r"[^a-z0-9_\s$%]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def explain(message, top_n=8):
    vec = xai_model.named_steps["tfidf"]
    clf = xai_model.named_steps["clf"]
    x_vectorized = vec.transform([clean_text(message)])
    names = vec.get_feature_names_out()
    coefs = clf.coef_[0]
    idx = x_vectorized.nonzero()[1]
    pairs = [(names[i], float(x_vectorized[0, i] * coefs[i])) for i in idx]
    pairs = sorted(pairs, key=lambda item: abs(item[1]), reverse=True)[:top_n]
    return [{"token": token, "score": round(score, 4)} for token, score in pairs]


def risk_level(probability):
    if probability >= 0.75:
        return "high"
    if probability >= 0.50:
        return "medium"
    return "low"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model": "CNP fraud attempt classifier"})


@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(force=True)
    message = payload.get("message", "")

    if not message.strip():
        return jsonify({"error": "message is required"}), 400

    probability = float(model.predict([message], verbose=0).ravel()[0])
    label = (
        "HIGH RISK: possible CNP fraud attempt / phishing"
        if probability >= 0.5
        else "LOW RISK: likely safe"
    )

    return jsonify(
        {
            "probability": round(probability, 4),
            "label": label,
            "risk_level": risk_level(probability),
            "xai_top_tokens": explain(message),
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
