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

if "start_time" not in st.session_state:
    st.session_state.start_time = None

# Settings in sidebar
st.sidebar.header("⚙️ Settings")

chunk_duration = st.sidebar.slider(
    "Recording chunk size (seconds)", 
    min_value=1, 
    max_value=10, 
    value=2, 
    step=1,
    help="How long each recording lasts"
)

total_duration = st.sidebar.slider(
    "Total listening time (seconds)", 
    min_value=10, 
    max_value=300, 
    value=30, 
    step=10,
    help="How long to keep listening (0 = infinite)"
)

infinite_mode = st.sidebar.checkbox("Infinite mode (listen until stopped)", value=False)

# Buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("▶️ Start Listening", type="primary"):
        st.session_state.running = True
        st.session_state.start_time = time.time()

with col2:
    if st.button("⏹️ Stop"):
        st.session_state.running = False
        st.session_state.start_time = None

with col3:
    if st.button("🗑️ Clear History"):
        st.session_state.history = []

st.divider()

status = st.empty()
output = st.container()

# Main loop
if st.session_state.running:
    # Check if time limit reached (unless infinite mode)
    if not infinite_mode:
        elapsed = time.time() - st.session_state.start_time
        remaining = total_duration - elapsed
        
        if remaining <= 0:
            status.info(f"✅ Finished listening for {total_duration} seconds")
            st.session_state.running = False
            st.session_state.start_time = None
            st.rerun()
    
    # Show status
    if infinite_mode:
        elapsed = time.time() - st.session_state.start_time
        status.success(f"🎧 Listening... (elapsed: {elapsed:.1f}s)")
    else:
        elapsed = time.time() - st.session_state.start_time
        remaining = total_duration - elapsed
        status.success(f"🎧 Listening... {remaining:.1f}s remaining")
    
    try:
        # Process audio with custom chunk size
        result = process_audio(seconds=chunk_duration)
        result["timestamp"] = time.strftime("%H:%M:%S")
        st.session_state.history.insert(0, result)
        
        time.sleep(0.1)
        st.rerun()
    
    except Exception as e:
        status.error(f"Error: {str(e)}")
        st.session_state.running = False
else:
    status.info("Click **Start Listening** to begin")

# Display history
with output:
    st.subheader("Recent Detections")
    if st.session_state.history:
        # Show more history items for longer sessions
        max_items = 30 if infinite_mode else 20
        for item in st.session_state.history[:max_items]:
            timestamp = item.get("timestamp", "")
            if item["type"] == "speech":
                st.markdown(f"`{timestamp}` 🗣️ **Speech:** {item['result']}")
            else:
                st.markdown(f"`{timestamp}` 🔊 **Sound:** {item['result']}")
    else:
        st.info("No detections yet. Start listening to see results here.")

# Statistics
if st.session_state.history:
    st.divider()
    st.subheader("📊 Statistics")
    speech_count = sum(1 for item in st.session_state.history if item["type"] == "speech")
    sound_count = len(st.session_state.history) - speech_count
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Detections", len(st.session_state.history))
    with col2:
        st.metric("Speech", speech_count)
    with col3:
        st.metric("Sounds", sound_count)