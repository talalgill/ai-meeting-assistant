import os
import time
from ai_service import AIService
from audio_recorder import recorder
from dotenv import load_dotenv

def ultimate_audit():
    load_dotenv()
    print("--- ULTIMATE HYBRID HARDWARE AUDIT ---")
    
    # 1. Hardware Recording
    print("Recording 3 seconds of live environment...")
    recorder.start()
    time.sleep(3)
    audio_path = recorder.stop()
    
    if not audio_path or not os.path.exists(audio_path):
        print("ERROR: Hardware recording failed.")
        return

    # 2. Hybrid Analysis
    try:
        print(f"Feeding hardware file ({os.path.getsize(audio_path)/1024:.1f} KB) into Hybrid AI...")
        result = AIService.generate_notes(audio_path)
        
        print("\n--- LIVE VERIFICATION PAYLOAD ---")
        print(f"Source: {result.get('source')}")
        print(f"Transit: {result.get('transcript')[:100]}")
        print(f"Summary: {result.get('summary')[:100]}")
        
        if result.get("source") == "HYBRID AI (Local+Cloud)":
            print("\nVERIFICATION: SUCCESS. Hybrid Intelligence is fully operational.")
        else:
            print("\nVERIFICATION: FAILED. Check API key status.")
            
    except Exception as e:
        print(f"Pipeline Audit CRASHED: {e}")

if __name__ == "__main__":
    ultimate_audit()
