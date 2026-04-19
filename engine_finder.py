import os
import requests
from dotenv import load_dotenv

def find_engine():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: No API Key")
        return

    # 1. Get List of candidate models for this key
    url = f"https://generativelanguage.googleapis.com/v1/models?key={api_key}"
    try:
        r = requests.get(url)
        r.raise_for_status()
        models_data = r.json().get('models', [])
    except Exception as e:
        print(f"FAILED to fetch model list: {e}")
        return

    print(f"--- AUTHORIZED ENGINE DISCOVERY ({len(models_data)} models) ---")
    
    # 2. Test each candidate
    for m in models_data:
        name = m['name'] # This looks like 'models/gemini-1.5-flash'
        # Skip models that don't support generateContent
        if 'generateContent' not in m.get('supportedGenerationMethods', []):
            continue
            
        print(f"Testing {name}...", end=" ")
        # Try stable v1 first
        gen_url = f"https://generativelanguage.googleapis.com/v1/{name}:generateContent?key={api_key}"
        try:
            res = requests.post(gen_url, json={'contents': [{'parts': [{'text': 'hi'}]}]}, timeout=5)
            if res.status_code == 200:
                print(f"SUCCESS (v1)")
                print(f"  --> FOUND STABLE PATH: {name}")
                return # STOP AT FIRST SUCCESS
            else:
                # Try v1beta as fallback
                beta_url = f"https://generativelanguage.googleapis.com/v1beta/{name}:generateContent?key={api_key}"
                res_beta = requests.post(beta_url, json={'contents': [{'parts': [{'text': 'hi'}]}]}, timeout=5)
                if res_beta.status_code == 200:
                    print(f"SUCCESS (v1beta)")
                    print(f"  --> FOUND BETA PATH: {name}")
                    return
                else:
                    print(f"FAILED (v1: {res.status_code}, v1beta: {res_beta.status_code})")
        except Exception as e:
            print(f"ERROR ({e})")

    print("\nERROR: No functional Gemini engine found for this API Key.")

if __name__ == "__main__":
    find_engine()
