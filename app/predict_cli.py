# app/predict_cli.py
import requests
import sys

message = " ".join(sys.argv[1:]) or "Your card has been blocked. Verify your account now using this link."

response = requests.post("http://127.0.0.1:5000/predict", json={"message": message}, timeout=10)
response.raise_for_status()
print(response.json())
