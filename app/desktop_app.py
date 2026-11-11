# app/desktop_app.py
import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_URL = "http://127.0.0.1:5000/predict"


def analyse():
    message = txt.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning("Missing input", "Paste an email or payment-related message first.")
        return

    try:
        response = requests.post(API_URL, json={"message": message}, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as exc:
        messagebox.showerror(
            "API error",
            f"Could not reach the Flask API. Start it first.\n\n{exc}",
        )
        return

    result.set(
        f"{data['label']} | Probability: {data['probability']} | Risk: {data['risk_level'].upper()}"
    )

    xai.delete("1.0", tk.END)
    for item in data.get("xai_top_tokens", []):
        direction = "raises risk" if item["score"] > 0 else "reduces risk"
        xai.insert(tk.END, f"- {item['token']}: {item['score']} ({direction})\n")


root = tk.Tk()
root.title("ITRI625 CNP Fraud Attempt Detector")
root.geometry("850x620")
root.configure(bg="#F4F0FA")

style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=8)
style.configure("TLabel", background="#F4F0FA", font=("Segoe UI", 11))

header = tk.Label(
    root,
    text="Card-not-present Fraud Attempt Detection",
    bg="#5B2C83",
    fg="white",
    font=("Segoe UI", 18, "bold"),
    pady=12,
)
header.pack(fill="x")

frame = tk.Frame(root, bg="#F4F0FA", padx=18, pady=15)
frame.pack(fill="both", expand=True)

tk.Label(
    frame,
    text="Paste email/message text:",
    bg="#F4F0FA",
    font=("Segoe UI", 11, "bold"),
).pack(anchor="w")

txt = tk.Text(frame, height=13, wrap="word", font=("Segoe UI", 10))
txt.pack(fill="both", expand=False, pady=6)

ttk.Button(frame, text="Analyse risk", command=analyse).pack(anchor="w", pady=8)

result = tk.StringVar(value="Result will appear here.")
tk.Label(
    frame,
    textvariable=result,
    bg="#F4F0FA",
    fg="#5B2C83",
    font=("Segoe UI", 12, "bold"),
    wraplength=780,
).pack(anchor="w", pady=8)

tk.Label(
    frame,
    text="Explanation tokens:",
    bg="#F4F0FA",
    font=("Segoe UI", 11, "bold"),
).pack(anchor="w")

xai = tk.Text(frame, height=9, wrap="word", font=("Consolas", 10))
xai.pack(fill="both", expand=True, pady=6)

root.mainloop()
