from audio_utils import record_audio
from speech_utils import is_speech, transcribe
from sound_utils import classify_sound

def process_audio(seconds=2):
    audio = record_audio(seconds)

    if is_speech(audio):
        text = transcribe(audio)
        return {
            "type": "speech",
            "result": text
        }
    else:
        sound = classify_sound(audio)
        return {
            "type": "sound",
            "result": sound
        }






