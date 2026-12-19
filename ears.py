import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel("base.en", device="cpu", compute_type="int8")

def listen(seconds=5):
    print("Listening...")
    audio = sd.rec(int(seconds * 16000), samplerate=16000, channels=1, dtype="float32")
    sd.wait()
    segments, _ = model.transcribe(audio.flatten(), language="en")
    return " ".join(s.text for s in segments).strip()

if __name__ == "__main__":
    print("You said:", listen())
