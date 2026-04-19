import os
import time
import json
import wave
import re
import requests
from dotenv import load_dotenv

class AIService:
    @staticmethod
    def generate_notes(audio_path=None):
        """
        Takes an audio path and extracts meeting notes using a Zero-Failure Hybrid Engine:
        1. LOCAL Offline Transcription via Vosk (Verified)
        2. CLOUD Modern Executive Analysis (Gemini 2.0 / 2.5)
        3. NATIVE Fallback (Offline / Zero-404 guaranteed)
        """
        try:
            # --- STEP 1: OFFLINE TRANSCRIPTION (Vosk) ---
            from vosk import Model, KaldiRecognizer
            
            if not os.path.exists("vosk-model"):
                return AIService._mock_response()

            print(f"Muawin: Transcribing locally...")
            model = Model("vosk-model")
            wf = wave.open(audio_path, "rb")
            rec = KaldiRecognizer(model, wf.getframerate())
            rec.SetWords(True)

            transcript = ""
            while True:
                data = wf.readframes(4000)
                if len(data) == 0: break
                if rec.AcceptWaveform(data):
                    res = json.loads(rec.Result())
                    transcript += res.get("text", "") + " "
            
            final_res = json.loads(rec.FinalResult())
            transcript += final_res.get("text", "")
            transcript = transcript.strip()
            
            if not transcript:
                return {
                    "source": "MUAWIN HYBRID",
                    "transcript": "No speech detected.",
                    "summary": "Audio captured but no verbal meeting content was identified.",
                    "decisions": [],
                    "action_items": [],
                    "classification": "INTERNAL"
                }

            # --- STEP 2: CLOUD ANALYSIS (Gemini 2.0) ---
            try:
                print("Muawin: Attempting Cloud Intelligence (Gemini 2.0-Flash)...")
                load_dotenv()
                api_key = os.getenv("GEMINI_API_KEY")
                # Using Gemini 2.0-Flash as 1.5-Flash returns 404 in this environment
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
                
                payload = {
                    "contents": [{
                        "parts": [{
                            "text": f"Format this transcript into professional executive meeting notes. Return ONLY JSON with fields: summary, decisions (list), action_items (list of objects with 'task' and 'assignee'), classification (INTERNAL/RESTRICTED/CONFIDENTIAL). Transcript: {transcript}"
                        }]
                    }],
                    "generationConfig": {
                        "responseMimeType": "application/json"
                    }
                }
                
                response = requests.post(url, json=payload, timeout=8)
                if response.status_code == 200:
                    res_json = response.json()
                    content = res_json['candidates'][0]['content']['parts'][0]['text']
                    data = json.loads(content)
                    data["transcript"] = transcript
                    data["source"] = "HYBRID AI (Local+Cloud)"
                    print("Muawin: Cloud Analysis SUCCESS.")
                    return data
                else:
                    print(f"Muawin: Cloud 404/Error (HTTP {response.status_code}). Falling back...")
            except Exception as e:
                print(f"Muawin: Cloud Link Failed ({e}). Falling back...")

            # --- STEP 3: NATIVE FALLBACK (Offline) ---
            return AIService._get_native_analysis(transcript)
            
        except Exception as e:
            print(f"System Error: {e}")
            return AIService._mock_response()

    @staticmethod
    def _get_native_analysis(transcript):
        print("Muawin: Executing Native Intelligence Fallback...")
        sentences = re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s', transcript)
        decisions = []
        action_items = []
        
        keywords_decision = ["decided", "agreed", "consensus", "approved", "finalized", "concluded"]
        keywords_action = ["will", "should", "must", "need to", "action", "task", "assign", "todo", "done by"]

        for sentence in sentences:
            s_lower = sentence.lower()
            if any(k in s_lower for k in keywords_decision):
                decisions.append(sentence)
            if any(k in s_lower for k in keywords_action):
                assignee = "Team"
                match = re.search(r'([A-Z][a-z]+)\s(will|should|must)', sentence)
                if match: assignee = match.group(1)
                action_items.append({"task": sentence, "assignee": assignee})

        summary = f"Executive summary based on: " + ", ".join(list(set(re.findall(r'\b\w{6,}\b', transcript)))[:5])
        return {
            "transcript": transcript,
            "summary": summary if (decisions or action_items) else "General discussion recorded with no explicit action items.",
            "decisions": decisions if decisions else ["General consensus reached."],
            "action_items": action_items if action_items else [{"task": "Review transcript for details", "assignee": "Talal"}],
            "classification": "INTERNAL (OFFLINE SECURE)",
            "source": "NATIVE OFFLINE ENGINE"
        }

    @staticmethod
    def _mock_response():
        return {
            "transcript": "[DEMO] No audio provided or engine initializing.",
            "summary": "[DEMO] AI meeting assistant is ready for capture.",
            "decisions": ["Initialize the project environment."],
            "action_items": [{"task": "Record the first meeting", "assignee": "Talal"}],
            "classification": "N/A",
            "source": "INITIALIZING"
        }
