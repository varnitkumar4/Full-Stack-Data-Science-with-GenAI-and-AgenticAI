import streamlit as st
from deep_translator import GoogleTranslator
from deep_translator.exceptions import TooManyRequests
import pandas as pd
import os
from gtts import gTTS, gTTSError
import base64
import time
import requests
from functools import lru_cache
import threading

# read language dataset
df = pd.read_csv(r'C:\Users\Test\Artificial Intelligence\01_nlp\Project\MULTIPLE LANGUAGE TRANSLATION\MULTIPLE LANGUAGE TRANSLATION\language.csv')
df.dropna(inplace=True)
lang = df['name'].to_list()
langlist = tuple(lang)
langcode = df['iso'].to_list()

# create dictionary of language and 2 letter langcode
lang_array = {lang[i]: langcode[i] for i in range(len(langcode))}

# layout
st.title("Language-Translation")

with st.form("translation_form"):
    inputtext = st.text_area("Hi Please Enter text here to Translate", height=100)
    submit_button = st.form_submit_button(label="Translate 🚀")

choice = st.sidebar.radio('SELECT LANGUAGE', langlist)

speech_langs = {
    "af": "Afrikaans", "ar": "Arabic", "bg": "Bulgarian", "bn": "Bengali",
    "bs": "Bosnian", "ca": "Catalan", "cs": "Czech", "cy": "Welsh",
    "da": "Danish", "de": "German", "el": "Greek", "en": "English",
    "eo": "Esperanto", "es": "Spanish", "et": "Estonian", "fi": "Finnish",
    "fr": "French", "gu": "Gujarati", "od": "odia", "hi": "Hindi",
    "hr": "Croatian", "hu": "Hungarian", "hy": "Armenian", "id": "Indonesian",
    "is": "Icelandic", "it": "Italian", "ja": "Japanese", "jw": "Javanese",
    "km": "Khmer", "kn": "Kannada", "ko": "Korean", "la": "Latin",
    "lv": "Latvian", "mk": "Macedonian", "ml": "Malayalam", "mr": "Marathi",
    "my": "Myanmar (Burmese)", "ne": "Nepali", "nl": "Dutch", "no": "Norwegian",
    "pl": "Polish", "pt": "Portuguese", "ro": "Romanian", "ru": "Russian",
    "si": "Sinhala", "sk": "Slovak", "sq": "Albanian", "sr": "Serbian",
    "su": "Sundanese", "sv": "Swedish", "sw": "Swahili", "ta": "Tamil",
    "te": "Telugu", "th": "Thai", "tl": "Filipino", "tr": "Turkish",
    "uk": "Ukrainian", "ur": "Urdu", "vi": "Vietnamese", "zh-CN": "Chinese",
    "ow": "Odia",
}

def get_binary_file_downloader_html(bin_file, file_label='File'):
    with open(bin_file, 'rb') as f:
        data = f.read()
    bin_str = base64.b64encode(data).decode()
    href = f'<a href="data:application/octet-stream;base64,{bin_str}" download="{os.path.basename(bin_file)}">Download {file_label}</a>'
    return href

# --- ANTI-429 FIX: Connection Pooling + Caching ---
_session = None
_translator = None
_inflight = threading.Semaphore(4)

def _install_session():
    global _session
    try:
        from deep_translator import google as _google
        _session = requests.Session()
        _session.headers.update({"User-Agent": "Mozilla/5.0 (compatible; StreamlitTranslator/1.0)"})
        adapter = requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=8)
        _session.mount("https://", adapter)
        _session.mount("http://", adapter)

        class _SessionShim:
            def get(*args, **kwargs):
                kwargs.setdefault("timeout", 10)
                return _session.get(*args, **kwargs)
        _google.requests = _SessionShim
    except Exception:
        pass

def get_translator():
    global _translator
    if _translator is None:
        _install_session()
        _translator = GoogleTranslator(source="auto", target="en")
    return _translator

@lru_cache(maxsize=512)
def _translate_uncached(text, target_lang):
    delay = 1.0
    for attempt in range(3):
        try:
            with _inflight:
                # Recreate translator if target language changed
                translator = GoogleTranslator(source="auto", target=target_lang)
                return translator.translate(text)
        except TooManyRequests:
            if attempt < 2:
                time.sleep(delay)
                delay *= 2
            else:
                raise
    raise RuntimeError("Translation failed after retries.")

def translate_with_retry(text, target_lang):
    return _translate_uncached(text, target_lang)
# --- END ANTI-429 FIX ---

c1, c2 = st.columns([4, 3])

if submit_button and len(inputtext) > 0:
    try:
        output = translate_with_retry(inputtext, lang_array[choice])
        
        with c1:
            st.text_area("TRANSLATED TEXT", output, height=200)
            
        if choice in speech_langs.values():
            with c2:
                try:
                    aud_file = gTTS(text=output, lang=lang_array[choice], slow=False)
                    aud_file.save("lang.mp3")
                    audio_file_read = open('lang.mp3', 'rb')
                    audio_bytes = audio_file_read.read()
                    st.audio(audio_bytes, format='audio/mp3')
                    st.markdown(get_binary_file_downloader_html("lang.mp3", 'Audio File'), unsafe_allow_html=True)
                except gTTSError as e:
                    if "429" in str(e):
                        st.warning("⚠️ Audio limit reached. Please wait a minute.")
                    else:
                        st.error(f"TTS Error: {e}")
                except Exception as e:
                    st.error(f"Audio Error: {e}")
                    
    except TooManyRequests:
        st.error("Google Translate ne aapke IP ko block kar diya hai.")
        st.info("Kripya Mobile Hotspot connect karein ya 30 minute wait karein.")
    except Exception as e:
        st.error(f"Translation Error: {e}")