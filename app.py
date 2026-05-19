import streamlit as st
import requests
import tempfile

API_BASE = "https://simply-nonpersistent-irena.ngrok-free.dev"

st.set_page_config(
    page_title="Supertonic Arabic TTS",
    page_icon="🎤",
    layout="centered"
)

st.title("🎤 Supertonic Arabic TTS Demo")

text = st.text_area(
    "Enter Arabic text",
    value="مرحبا، هذا اختبار لتحويل النص العربي إلى صوت.",
    height=150
)

speed = st.slider(
    "Speech Speed",
    min_value=0.7,
    max_value=2.0,
    value=1.0,
    step=0.1
)

if st.button("Generate Speech"):

    if not text.strip():
        st.warning("Please enter text")
        st.stop()

    with st.spinner("Generating audio..."):

        try:
            # Call your API
            response = requests.get(
                f"{API_BASE}/tts",
                params={
                    "text": text,
                    "speed": speed
                },
                timeout=120
            )

            response.raise_for_status()

            data = response.json()

            # audio_url from API response
            audio_url = data["audio_url"]

            # download audio
            audio_response = requests.get(
                f"{API_BASE}{audio_url}"
            )

            audio_response.raise_for_status()

            # save temp wav
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                tmp.write(audio_response.content)
                temp_path = tmp.name

            st.success("Audio generated successfully!")

            st.audio(temp_path, format="audio/wav")

            st.json(data)

        except Exception as e:
            st.error(f"Error: {e}")