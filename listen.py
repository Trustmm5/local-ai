import queue
import numpy as np
import sounddevice as sd
import torch
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
BLOCK = 512
SILENCE_SECONDS = 1.0
SPEECH_THRESHOLD = 0.5
PRE_ROLL_BLOCKS = 10

print("Loading speech models...")
vad_model, _ = torch.hub.load("snakers4/silero-vad", "silero_vad")
stt = WhisperModel("medium.en", device="cpu", compute_type="int8")

audio_q = queue.Queue()

def _callback(indata, frames, time_info, status):
    audio_q.put(indata[:, 0].copy())

def listen_once():
    vad_model.reset_states()
    pre_roll = []
    recorded = []
    speaking = False
    silent_blocks = 0
    max_silent = int(SILENCE_SECONDS * SAMPLE_RATE / BLOCK)

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="float32",
                        blocksize=BLOCK, callback=_callback):
        while True:
            block = audio_q.get()
            prob = vad_model(torch.from_numpy(block), SAMPLE_RATE).item()

            if not speaking:
                pre_roll.append(block)
                pre_roll = pre_roll[-PRE_ROLL_BLOCKS:]
                if prob > SPEECH_THRESHOLD:
                    speaking = True
                    recorded = list(pre_roll)
                    silent_blocks = 0
            else:
                recorded.append(block)
                if prob > SPEECH_THRESHOLD:
                    silent_blocks = 0
                else:
                    silent_blocks += 1
                    if silent_blocks >= max_silent:
                        break

    audio = np.concatenate(recorded)
    segments, _ = stt.transcribe(audio, language="en", beam_size=5,
                                 vad_filter=False)
    return " ".join(s.text.strip() for s in segments).strip()

if __name__ == "__main__":
    print("Say something. Press Control+C to stop.")
    while True:
        text = listen_once()
        if text:
            print("You said:", text)
