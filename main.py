import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr
import io

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

# ---------------------------
# Header
# ---------------------------
st.subheader("🌍 Language Translation Tool")
st.caption("Translate text instantly using voice or text input with audio playback.")

st.divider()

# ---------------------------
# Languages
# ---------------------------
languages = {
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "Arabic": "ar",
    "German": "de",
    "Hindi": "hi",
    "Turkish": "tr",
    "Chinese (Simplified)": "zh-CN",
}

# ---------------------------
# Session State
# ---------------------------
if "voice_text" not in st.session_state:
    st.session_state.voice_text = ""

# ---------------------------
# Dashboard Metrics
# ---------------------------
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Languages", len(languages))

with c2:
    st.metric("Voice Input", "✓")

with c3:
    st.metric("Audio Output", "✓")

st.write("")

# ---------------------------
# Main Card
# ---------------------------
with st.container(border=True):

    tab1, tab2 = st.tabs(["🎤 Voice Input", "⌨️ Text Input"])

    # -----------------------
    # Voice Input Tab
    # -----------------------
    with tab1:

        st.write("Click the button and start speaking.")

        if st.button("🎙️ Start Listening", use_container_width=True):

            recognizer = sr.Recognizer()

            try:
                with sr.Microphone() as source:

                    st.info("Listening... Speak now.")

                    audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=8
                    )

                    recognized = recognizer.recognize_google(audio)

                    st.session_state.voice_text = recognized

                    st.success("Speech captured successfully!")
                    st.write(f"**Detected Text:** {recognized}")

            except sr.WaitTimeoutError:
                st.error("No speech detected. Try again.")

            except sr.UnknownValueError:
                st.error("Could not understand the audio.")

            except sr.RequestError as e:
                st.error(f"Speech service error: {e}")

    # -----------------------
    # Text Input Tab
    # -----------------------
    with tab2:

        text = st.text_area(
            "Enter Text",
            value=st.session_state.voice_text,
            height=150,
            placeholder="Type something to translate..."
        )

    st.divider()

    # -----------------------
    # Language Selection
    # -----------------------
    col1, col2 = st.columns([2, 1])

    with col1:
        target_lang_name = st.selectbox(
            "Target Language",
            list(languages.keys())
        )

    with col2:
        st.metric(
            "Selected",
            target_lang_name
        )

    st.write("")

    translate_clicked = st.button(
        "🚀 Translate",
        type="primary",
        use_container_width=True
    )

# ---------------------------
# Translation Logic
# ---------------------------
if translate_clicked:

    if text.strip():

        try:
            target_lang = languages[target_lang_name]

            translated = GoogleTranslator(
                source="en",
                target=target_lang
            ).translate(text)

            st.divider()

            st.subheader("✨ Translation Result")

            with st.chat_message("assistant"):
                st.write(translated)

            # Text-to-Speech
            tts = gTTS(
                text=translated,
                lang=target_lang
            )

            audio_buffer = io.BytesIO()
            tts.write_to_fp(audio_buffer)
            audio_buffer.seek(0)

            st.audio(
                audio_buffer,
                format="audio/mp3"
            )

            st.success("Translation completed successfully.")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter some text first.")
