import os
import urllib.request
import zipfile

def setup_offline_model():
    print("--- OFFLINE MODEL SETUP START ---")
    model_dir = "vosk-model"
    model_url = "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
    zip_name = "model.zip"

    if os.path.exists(model_dir):
        print(f"Model directory '{model_dir}' already exists. Skipping download.")
        return

    try:
        print(f"Downloading model from {model_url}...")
        urllib.request.urlretrieve(model_url, zip_name)
        
        print("Extracting model...")
        with zipfile.ZipFile(zip_name, 'r') as z:
            z.extractall(".")
            
        # The zip contains a folder named 'vosk-model-small-en-us-0.15'
        # Let's rename it for easy access
        extracted_folder = "vosk-model-small-en-us-0.15"
        if os.path.exists(extracted_folder):
            os.rename(extracted_folder, model_dir)
            print(f"Model successfully installed to '{model_dir}'.")
        else:
            print("ERROR: Extracted folder name was unexpected.")
            
        if os.path.exists(zip_name):
            os.remove(zip_name)
            
    except Exception as e:
        print(f"Model Setup FAILED: {e}")

if __name__ == "__main__":
    setup_offline_model()
