import streamlit as st
import requests
import tempfile
import time

API_BASE = "https://simply-nonpersistent-irena.ngrok-free.dev"

st.set_page_config(
    page_title="Supertonic Arabic TTS",
    page_icon="🎤",
    layout="centered"
)

st.title("🎤 Supertonic Arabic TTS Demo")

st.markdown("Test Arabic text-to-speech generation with latency measurement.")

# Text input
text = st.text_area(
    "Enter Arabic text",
    value="مرحبا، هذا اختبار لتحويل النص العربي إلى صوت باستخدام سوبر سونيك.",
    height=150
)

# Speed control
speed = st.slider(
    "Speech Speed",
    min_value=0.7,
    max_value=2.0,
    value=1.0,
    step=0.1
)

# Steps control
steps = st.slider(
    "Quality Steps",
    min_value=5,
    max_value=12,
    value=8,
    step=1
)

if st.button("🎧 Generate Speech"):

    if not text.strip():
        st.warning("Please enter text.")
        st.stop()

    with st.spinner("Generating speech..."):

        try:
            # Measure latency
            start_time = time.perf_counter()

            response = requests.get(
                f"{API_BASE}/tts",
                params={
                    "text": text,
                    "speed": speed,
                    "steps": steps
                },
                timeout=120
            )

            end_time = time.perf_counter()

            latency_ms = (end_time - start_time) * 1000

            response.raise_for_status()

            data = response.json()

            audio_url = data["audio_url"]

            # Download generated audio
            audio_response = requests.get(
                f"{API_BASE}{audio_url}",
                timeout=120
            )

            audio_response.raise_for_status()

            # Save temp wav
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                tmp.write(audio_response.content)
                temp_path = tmp.name

            st.success("✅ Audio generated successfully!")

            # Metrics
            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    label="Latency",
                    value=f"{latency_ms:.2f} ms"
                )

            with col2:
                duration = data.get("duration", 0)
                st.metric(
                    label="Audio Duration",
                    value=f"{duration:.2f} sec"
                )

            # Audio player
            st.audio(temp_path, format="audio/wav")

            # API response
            with st.expander("API Response"):
                st.json(data)

        except requests.exceptions.RequestException as e:
            st.error(f"Request Error: {e}")

        except Exception as e:
            st.error(f"Unexpected Error: {e}")