import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

# Page settings
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Language Translation Tool")
st.write("Translate text between multiple languages instantly")

st.markdown("---")

# Languages dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Korean": "ko"
}

# Text input
text = st.text_area(
    "Enter text to translate",
    placeholder="Type something here..."
)

# Session state defaults
if "source_lang" not in st.session_state:
    st.session_state.source_lang = "English"

if "target_lang" not in st.session_state:
    st.session_state.target_lang = "Hindi"

# Layout columns
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        list(languages.keys()),
        index=list(languages.keys()).index(
            st.session_state.source_lang
        )
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=list(languages.keys()).index(
            st.session_state.target_lang
        )
    )

# Swap button
if st.button("🔄 Swap Languages"):
    st.session_state.source_lang, st.session_state.target_lang = (
        st.session_state.target_lang,
        st.session_state.source_lang
    )
    st.rerun()

# Translate button
if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text")

    elif source_lang == target_lang:
        st.warning(
            "Source and target language cannot be same"
        )

    else:
        try:
            translated_text = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            # Save translation
            st.session_state["translated_text"] = translated_text

            # Generate speech
            tts = gTTS(
                text=translated_text,
                slow=False
            )

            tts.save("translated_audio.mp3")

        except Exception:
            st.error(
                "Translation failed. Please try again."
            )

# Show result
if "translated_text" in st.session_state:

    st.markdown("---")
    st.subheader("Translated Text")

    st.success(
        st.session_state["translated_text"]
    )

    st.text_area(
        "Copy Translation",
        st.session_state["translated_text"],
        height=100
    )

    # Audio player
    audio_file = open(
        "translated_audio.mp3",
        "rb"
    )

    st.audio(
        audio_file.read(),
        format="audio/mp3"
    )

# Footer
st.markdown("---")
st.caption(
    "Built using Streamlit, Google Translator API, and gTTS"
)