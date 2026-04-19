import os
import wave
import json
from vosk import Model, KaldiRecognizer

def test_transcription():
    print("--- MINIMALIST VOSK PROBE ---")
    model_path = "vosk-model"
    audio_file = "recording.wav"

    if not os.path.exists(model_path):
        print("ERROR: Model missing.")
        return

    if not os.path.exists(audio_file):
        print("ERROR: recording.wav missing.")
        return

    try:
        model = Model(model_path)
        wf = wave.open(audio_file, "rb")
        rec = KaldiRecognizer(model, wf.getframerate())
        
        while True:
            data = wf.readframes(4000)
            if len(data) == 0: break
            if rec.AcceptWaveform(data): pass
            
        res = json.loads(rec.FinalResult())
        print(f"TRANSCRIPT_RESULT: {res.get('text', 'NO SPEECH DETECTED')}")
        
    except Exception as e:
        print(f"PROBE_CRASH: {e}")

if __name__ == "__main__":
    test_transcription()
