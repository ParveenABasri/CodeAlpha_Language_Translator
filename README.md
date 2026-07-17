# ◈ Voxora — Translate Across Worlds

A language translation web app built with **Python**, **Streamlit**, and **deep-translator**. It translates text across 20+ languages, shows English transliteration, and can play the result with text-to-speech.

This project was built for the **CodeAlpha Internship** task. It includes a dark teal UI, session history, TTS, word/character counts, and `.txt` export.

---

## Features

* High-contrast teal/coral UI with readable inputs and outputs
* Auto source-language detection
* 20+ languages (English, Hindi, Kannada, Tamil, Telugu, Malayalam, Marathi, Bengali, Gujarati, Urdu, French, German, Spanish, Italian, Portuguese, Russian, Arabic, Japanese, Korean, Chinese, and more)
* English transliteration next to the native translation
* Swap source/target languages, or clear the workspace
* Word and character counters
* Text-to-speech playback (gTTS)
* Session history in the sidebar
* Download translation + transliteration as `.txt`

---

## Tech Stack

* **UI**: [Streamlit](https://streamlit.io/)
* **Translation**: [deep-translator](https://github.com/nidhaloff/deep-translator) (GoogleTranslator)
* **TTS**: [gTTS](https://github.com/pndurette/gTTS)
* **Transliteration**: [Unidecode](https://pypi.org/project/Unidecode/)
* **Styling**: Custom CSS

---

## Setup

Python 3.8+ required.

```bash
cd lang_translator
pip install -r requirements.txt
```

---

## Run

```bash
streamlit run app.py
```

Then open the local URL from the terminal (usually `http://localhost:8501`).

---

## Possible improvements

* Save history in a database between sessions
* OCR for image text
* Translate uploaded PDF/DOCX/TXT files
* Option to switch translation providers (DeepL, Microsoft, etc.)
* Speech-to-text input
