import webrtcvad
import whisper
import numpy as np
from audio_utils import save_wav

vad = webrtcvad.Vad(2)  # aggressiveness: 0–3
model = whisper.load_model("base")

FRAME_DURATION = 30  # ms
SAMPLE_RATE = 16000
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION / 1000)

def is_speech(audio):
    audio_bytes = audio.tobytes()
    for i in range(0, len(audio_bytes), FRAME_SIZE * 2):
        frame = audio_bytes[i:i + FRAME_SIZE * 2]
        if len(frame) == FRAME_SIZE * 2:
            if vad.is_speech(frame, SAMPLE_RATE):
                return True
    return False

def transcribe(audio):
    save_wav("temp.wav", audio)
    result = model.transcribe("temp.wav", fp16=False)
    return result["text"]
