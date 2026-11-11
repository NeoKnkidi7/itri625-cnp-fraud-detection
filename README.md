# ITRI625 CNP Fraud Attempt Detection

This code base implements a cybersecurity machine learning project for **card-not-present fraud attempt detection using phishing-style email/message text**.

The project includes:

- A full Jupyter training notebook
- A baseline TF-IDF Logistic Regression model for comparison and token-level XAI
- A deep learning BiLSTM + CNN text classifier using TensorFlow/Keras
- Metric logging and graph generation
- Saved artifacts for model reuse
- A Flask API with `/health` and `/predict`
- A Tkinter desktop application that calls the API
- A command-line prediction test script

## Folder Structure

```text
ITRI625_CNP_Fraud_Detection/
│  requirements.txt
│  README.md
│  .gitignore
├─data/
│    phishing_email.csv
├─notebooks/
│    01_training_notebook.ipynb
├─app/
│    api.py
│    desktop_app.py
│    predict_cli.py
├─artifacts/
│  │  final_model.keras
│  │  best_model.keras
│  │  xai_tfidf_logreg.joblib
│  │  training_metrics_log.csv
│  │  test_metrics.json
│  │  sample_predictions_with_xai.csv
│  └─figures/
│      loss_curve.png
│      accuracy_curve.png
│      validation_metrics_curve.png
│      confusion_matrix.png
│      roc_curve.png
│      precision_recall_curve.png
└─docs/
   └─screenshots/
```

## Setup on Windows Command Prompt

```bat
cd /d %USERPROFILE%\Documents
mkdir ITRI625_CNP_Fraud_Detection
cd ITRI625_CNP_Fraud_Detection
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name itri625-cnp-fraud --display-name "ITRI625 CNP Fraud"
jupyter lab
```

## Dataset

Place the phishing dataset CSV at:

```text
data/phishing_email.csv
```

The notebook automatically tries to infer text and label columns using common names such as:

- Text columns: `email text`, `text`, `body`, `message`, `email`, `content`, `subject`
- Label columns: `email type`, `label`, `class`, `is_phishing`, `type`, `category`

## Run the notebook

Open and run:

```text
notebooks/01_training_notebook.ipynb
```

The notebook produces model files, logs, metrics, graphs, and sample XAI outputs inside `artifacts/`.

## Start the Flask API

```bat
python app\api.py
```

Health check:

```text
http://127.0.0.1:5000/health
```

## Run the Desktop App

Open a second Command Prompt in the same project folder:

```bat
.venv\Scripts\activate
python app\desktop_app.py
```

## Test from Command Prompt

```bat
python app\predict_cli.py "Your bank card was used online. Click this link to verify your OTP."
```

## Important Notes

- The desktop app does not train the model. It sends text to the Flask API and displays the returned result.
- The API requires `artifacts/final_model.keras` and `artifacts/xai_tfidf_logreg.joblib`, which are created by the notebook.
- Use screenshots from the notebook, API, desktop app, and Git commit history as submission evidence.
