from ai_service import AIService
import os

def test():
    print("--- QUICK VERIFY START ---")
    if not os.path.exists("probe.wav"):
        print("ERROR: probe.wav missing")
        return
    
    result = AIService.generate_notes("probe.wav")
    print("\n--- RESULTS ---")
    print(f"Source: {result.get('source')}")
    print(f"Summary: {result.get('summary')}")
    print(f"Transcript: {result.get('transcript')[:100]}...")
    print("--- VERIFY COMPLETE ---")

if __name__ == "__main__":
    test()
