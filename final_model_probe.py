import os
import requests
from dotenv import load_dotenv

def final_audit():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: No API Key")
        return

    # Candidates for stable v1 text analysis
    candidates = [
        "gemini-1.5-flash",
        "gemini-1.5-pro",
        "gemini-1.0-pro",
        "gemini-pro"
    ]

    print("--- STABLE v1 PROTOCOL AUDIT ---")
    for m in candidates:
        try:
            url = f"https://generativelanguage.googleapis.com/v1/models/{m}:generateContent?key={api_key}"
            payload = {"contents": [{"parts": [{"text": "Hello. Response with 'OK' if you are active."}]}]}
            r = requests.post(url, json=payload, timeout=5)
            print(f"{m}: HTTP {r.status_code}")
            if r.status_code == 200:
                print(f"  --> [STABLE MATCH FOUND]: {m}")
        except Exception as e:
            print(f"{m}: ERROR ({e})")

if __name__ == "__main__":
    final_audit()
