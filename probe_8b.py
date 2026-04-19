import os
import google.generativeai as genai
from dotenv import load_dotenv

def probe_8b():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    genai.configure(api_key=api_key)
    
    m_name = "gemini-1.5-flash-8b"
    try:
        print(f"Testing {m_name} connection...", end=" ")
        model = genai.GenerativeModel(m_name)
        # Real server ping
        model.count_tokens("Stability verification.")
        print("SUCCESS")
    except Exception as e:
        print(f"FAILED ({str(e)})")

if __name__ == "__main__":
    probe_8b()
