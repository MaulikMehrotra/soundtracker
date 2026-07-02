import os

import numpy as np
import tensorflow as tf
import tensorflow_hub as hub

from audio_utils import SAMPLE_RATE

YAMNET_URL = "https://tfhub.dev/google/yamnet/1"


def load_yamnet():
    try:
        return hub.load(YAMNET_URL)
    except ValueError as e:
        if "incompatible/unknown type" in str(e):
            cache_dir = os.path.join(os.environ.get("TEMP", "/tmp"), "tfhub_modules")
            raise RuntimeError(
                f"YAMNet cache may be corrupted. Delete {cache_dir} and restart."
            ) from e
        raise


print("Loading YAMNet model...")
model = load_yamnet()

def classify_sound(audio):
    """
    Classify environmental sounds using YAMNet
    """
    # YAMNet expects float32 audio normalized to [-1, 1]
    audio_float = audio.astype(np.float32) / 32768.0
    
    # Run the model
    scores, embeddings, spectrogram = model(audio_float)
    
    # Get the top prediction
    class_scores = tf.reduce_mean(scores, axis=0)
    top_class = tf.argmax(class_scores)
    
    # Load class names
    class_map_path = model.class_map_path().numpy().decode('utf-8')
    class_names = []
    with tf.io.gfile.GFile(class_map_path) as f:
        for line in f:
            class_names.append(line.strip().split(',')[2])
    
    return class_names[top_class]