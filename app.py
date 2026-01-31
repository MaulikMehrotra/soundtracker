import streamlit as st
import time
from main_logic import process_audio

st.set_page_config(page_title="Real-Time Sound Classifier", layout="centered")

st.title("🎤 Real-Time Sound & Speech Classifier")

st.markdown("""
This app listens to your microphone and:
- 🗣️ Transcribes speech
- 🔊 Classifies environmental sounds
""")

# Session state
if "running" not in st.session_state:
    st.session_state.running = False

if "history" not in st.session_state:
    st.session_state.history = []

# Buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("▶️ Start Listening"):
        st.session_state.running = True

with col2:
    if st.button("⏹️ Stop"):
        st.session_state.running = False

st.divider()

status = st.empty()
output = st.container()

# Main loop
if st.session_state.running:
    status.success("Listening... Speak or make a sound 🎧")

    result = process_audio(seconds=2)

    st.session_state.history.insert(0, result)

    with output:
        for item in st.session_state.history[:10]:
            if item["type"] == "speech":
                st.markdown(f"🗣️ **Speech:** `{item['result']}`")
            else:
                st.markdown(f"🔊 **Sound:** `{item['result']}`")

    time.sleep(0.1)
else:
    status.info("Click **Start Listening** to begin")
