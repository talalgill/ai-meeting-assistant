import os
import google.generativeai as genai
from dotenv import load_dotenv

def probe_models():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: No API Key")
        return
        
    genai.configure(api_key=api_key, api_version='v1')
    candidates = [
        "gemini-1.5-flash",
        "gemini-1.5-flash-latest",
        "gemini-1.5-flash-001",
        "gemini-1.5-pro",
        "gemini-1.5-pro-latest"
    ]
    
    print("--- STRICT MODEL PROBE START ---")
    for m_name in candidates:
        try:
            print(f"Testing {m_name}...", end=" ")
            model = genai.GenerativeModel(m_name)
            # count_tokens forces a real API connection
            model.count_tokens("This is a stability test.")
            print("SUCCESS")
            # If we find one, we can stop or keep going. I'll search for first working one.
        except Exception as e:
            print(f"FAILED ({str(e)[:100]})")

if __name__ == "__main__":
    probe_models()
