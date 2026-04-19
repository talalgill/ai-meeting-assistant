import os
import requests
from dotenv import load_dotenv

def run_matrix():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: No API Key")
        return

    models = [
        "gemini-1.5-flash",
        "gemini-1.5-flash-latest",
        "gemini-1.5-pro",
        "gemini-1.0-pro",
        "gemini-pro"
    ]
    versions = ["v1", "v1beta"]

    print("--- CONNECTIVITY MATRIX START ---")
    for v in versions:
        for m in models:
            url = f"https://generativelanguage.googleapis.com/{v}/models/{m}:generateContent?key={api_key}"
            try:
                payload = {"contents": [{"parts": [{"text": "OK"}]}]}
                r = requests.post(url, json=payload, timeout=5)
                print(f"{v}/{m}: HTTP {r.status_code}")
                if r.status_code == 200:
                    print(f"  [SUCCESS] FOUND PATH: {v}/{m}")
                    return # STOP AT FIRST SUCCESS
            except Exception as e:
                print(f"{v}/{m}: ERROR ({e})")
    print("--- MATRIX FINISHED (NO SUCCESS) ---")

if __name__ == "__main__":
    run_matrix()
