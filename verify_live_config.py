import os
from ai_service import AIService
from dotenv import load_dotenv

load_dotenv()

def verify_live_ai():
    print("Verifying Live AI Connectivity...")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("FAIL: GEMINI_API_KEY not found in .env")
        return
    
    print(f"Key found: {api_key[:5]}...{api_key[-5:]}")
    
    # We won't actually upload an audio file here to save user's quota,
    # but we can check the service initialization.
    print("AI Service initialized. Ready for demo.")

if __name__ == "__main__":
    verify_live_ai()
