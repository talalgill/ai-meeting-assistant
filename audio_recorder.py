import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import threading
import queue
import time
import os

class AudioRecorder:
    def __init__(self, filename="recording.wav", sample_rate=16000):
        self.filename = filename
        self.sample_rate = sample_rate
        self.is_recording = False
        self.recording_data = []
        self._thread = None
        self._stop_event = threading.Event()

    def _record_thread(self):
        """Internal thread for capturing audio data."""
        print(f"Recording started... Saving to {self.filename}")
        with sd.InputStream(samplerate=self.sample_rate, channels=1, dtype='int16') as stream:
            while not self._stop_event.is_set():
                data, overflowed = stream.read(1024)
                if overflowed:
                    print("Warning: Input overflowed")
                self.recording_data.append(data.copy())

    def start(self):
        if self.is_recording:
            return
        self.is_recording = True
        self.recording_data = []
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._record_thread)
        self._thread.start()

    def stop(self):
        if not self.is_recording:
            return
        self.is_recording = False
        self._stop_event.set()
        if self._thread:
            self._thread.join()
        
        # Save to WAV
        if self.recording_data:
            full_data = np.concatenate(self.recording_data, axis=0)
            wav.write(self.filename, self.sample_rate, full_data)
            print(f"Recording saved: {self.filename} ({len(full_data)} samples)")
            return self.filename
        return None

# Singleton-like instance for simplicity in UI
recorder = AudioRecorder()
