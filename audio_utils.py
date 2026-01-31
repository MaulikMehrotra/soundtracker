import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav

SAMPLE_RATE = 16000

def record_audio(seconds=2):
    print("Listening...")
    audio = sd.rec(
        int(seconds * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype=np.int16
    )
    sd.wait()
    return audio.flatten()

def save_wav(filename, audio):
    wav.write(filename, SAMPLE_RATE, audio)
