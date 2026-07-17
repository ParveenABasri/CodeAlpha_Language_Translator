import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from unidecode import unidecode
import streamlit.components.v1 as components
import io
import datetime
import html

# --- PAGE SETUP ---
st.set_page_config(
    page_title="Voxora | Translate Across Worlds",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS FOR MODERN AESTHETICS ---
st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">

<style>
    :root {
        --bg-deep: #04161c;
        --bg-mid: #0a2a34;
        --surface: #123a46;
        --surface-raised: #1a4d5c;
        --border: #2dd4bf;
        --border-soft: #3d6b78;
        --text: #fffaf0;
        --text-muted: #a8d4c8;
        --accent: #2ee6a6;
        --accent-warm: #ff7a45;
        --translit: #ffe08a;
    }

    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', 'Outfit', sans-serif;
        color: var(--text) !important;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 12% 8%, rgba(46, 230, 166, 0.20) 0%, transparent 42%),
            radial-gradient(ellipse at 88% 5%, rgba(255, 122, 69, 0.16) 0%, transparent 38%),
            radial-gradient(ellipse at 50% 100%, rgba(45, 212, 191, 0.08) 0%, transparent 50%),
            linear-gradient(165deg, var(--bg-deep) 0%, var(--bg-mid) 55%, #06303c 100%);
        background-attachment: fixed;
    }

    /* Soft ambient drift — does not affect text contrast */
    .stApp::before {
        content: "";
        pointer-events: none;
        position: fixed;
        inset: 0;
        background:
            radial-gradient(circle at 20% 30%, rgba(46, 230, 166, 0.07) 0%, transparent 28%),
            radial-gradient(circle at 80% 60%, rgba(255, 122, 69, 0.06) 0%, transparent 26%);
        animation: ambientDrift 18s ease-in-out infinite alternate;
        z-index: 0;
    }

    @keyframes ambientDrift {
        0%   { transform: translate(0, 0) scale(1); opacity: 0.85; }
        100% { transform: translate(-2%, 1.5%) scale(1.05); opacity: 1; }
    }

    @keyframes brandRise {
        from { opacity: 0; transform: translateY(14px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    @keyframes underlineGrow {
        from { transform: scaleX(0); }
        to   { transform: scaleX(1); }
    }

    @keyframes shimmerSweep {
        0%   { background-position: 0% 50%; }
        100% { background-position: 100% 50%; }
    }

    /* Labels & body copy — warm ivory on cool teal */
    label, .stMarkdown, .stMarkdown p, .stMarkdown span,
    [data-testid="stWidgetLabel"] p, [data-testid="stMarkdownContainer"] p,
    h1, h2, h3, h4 {
        color: var(--text) !important;
    }

    .glass-card {
        background: linear-gradient(145deg, var(--surface) 0%, #0e3340 100%);
        border-radius: 16px;
        padding: 25px;
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.45);
        border: 2px solid var(--border-soft);
        margin-bottom: 20px;
        transition: border-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
    }

    .glass-card:hover {
        border-color: var(--accent);
        transform: translateY(-2px);
        box-shadow: 0 16px 44px rgba(0, 0, 0, 0.5);
    }

    .header-container {
        text-align: center;
        padding: 36px 10px 28px;
        margin-bottom: 12px;
        position: relative;
        animation: brandRise 0.7s ease-out both;
    }

    .brand-mark {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        margin-bottom: 10px;
    }

    .brand-glyph {
        width: 42px;
        height: 42px;
        border-radius: 12px;
        background: linear-gradient(135deg, var(--accent) 0%, #5eead4 50%, var(--accent-warm) 100%);
        color: #04161c;
        font-family: 'Syne', 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 1.35rem;
        line-height: 42px;
        text-align: center;
        box-shadow: 0 8px 24px rgba(46, 230, 166, 0.25);
    }

    .main-title {
        font-family: 'Syne', 'Outfit', sans-serif;
        font-weight: 800;
        font-size: clamp(2.6rem, 5vw, 3.75rem);
        background: linear-gradient(120deg, #2ee6a6 0%, #5eead4 35%, #ffb088 70%, #ff7a45 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -0.04em;
        margin: 0;
        animation: shimmerSweep 6s ease-in-out infinite alternate;
    }

    .brand-underline {
        width: 120px;
        height: 3px;
        margin: 14px auto 16px;
        border-radius: 999px;
        background: linear-gradient(90deg, transparent, var(--accent), var(--accent-warm), transparent);
        transform-origin: center;
        animation: underlineGrow 0.9s 0.25s ease-out both;
    }

    .brand-tag {
        display: inline-block;
        padding: 5px 14px;
        margin-bottom: 14px;
        border-radius: 999px;
        border: 1px solid var(--border-soft);
        background: rgba(4, 22, 28, 0.55);
        color: var(--accent) !important;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .sub-title {
        font-size: 1.08rem;
        color: var(--text-muted) !important;
        font-weight: 400;
        max-width: 560px;
        margin: 0 auto;
        line-height: 1.65;
    }

    .feature-row {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 10px;
        margin-top: 22px;
    }

    .feature-chip {
        padding: 7px 14px;
        border-radius: 10px;
        background: rgba(4, 22, 28, 0.7);
        border: 1px solid var(--border-soft);
        color: var(--text) !important;
        font-size: 0.82rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }

    .feature-chip span {
        color: var(--accent) !important;
        margin-right: 6px;
    }

    .sidebar-brand {
        padding: 8px 4px 18px;
        margin-bottom: 8px;
        border-bottom: 1px solid var(--border-soft);
    }

    .sidebar-brand-name {
        font-family: 'Syne', 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 1.45rem;
        background: linear-gradient(120deg, #2ee6a6, #ff7a45);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 4px;
    }

    .sidebar-brand-sub {
        color: var(--text-muted) !important;
        font-size: 0.82rem;
        margin: 0;
    }

    .app-footer {
        text-align: center;
        margin-top: 36px;
        padding: 22px 10px 8px;
        border-top: 1px solid var(--border-soft);
        color: var(--text-muted) !important;
        font-size: 0.85rem;
    }

    .app-footer strong {
        color: var(--accent) !important;
        font-family: 'Syne', sans-serif;
    }

    /* Input — dark teal field, bright ivory text */
    .stTextArea textarea {
        background-color: var(--bg-deep) !important;
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
        border: 2px solid var(--border-soft) !important;
        border-radius: 12px !important;
        font-size: 1.05rem !important;
        line-height: 1.6 !important;
        padding: 15px !important;
        caret-color: var(--accent) !important;
    }

    .stTextArea textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 3px rgba(46, 230, 166, 0.25) !important;
        background-color: #062028 !important;
        color: var(--text) !important;
        -webkit-text-fill-color: var(--text) !important;
    }

    .stTextArea textarea::placeholder {
        color: #6a9a90 !important;
        -webkit-text-fill-color: #6a9a90 !important;
        opacity: 1 !important;
    }

    /* Language selectboxes — force selected value text contrast */
    .st-key-src_lang [data-baseweb="select"] > div,
    .st-key-tgt_lang [data-baseweb="select"] > div,
    .stSelectbox [data-baseweb="select"] > div {
        background-color: #fffaf0 !important;
        background-image: none !important;
        border: 2px solid #2ee6a6 !important;
        border-radius: 10px !important;
        color: #04161c !important;
        -webkit-text-fill-color: #04161c !important;
        min-height: 44px !important;
    }

    .st-key-src_lang [data-baseweb="select"] *,
    .st-key-tgt_lang [data-baseweb="select"] *,
    .stSelectbox [data-baseweb="select"] * {
        color: #04161c !important;
        -webkit-text-fill-color: #04161c !important;
        fill: #04161c !important;
    }

    .st-key-src_lang [data-baseweb="select"] input,
    .st-key-tgt_lang [data-baseweb="select"] input,
    .stSelectbox [data-baseweb="select"] input {
        color: #04161c !important;
        -webkit-text-fill-color: #04161c !important;
        caret-color: #04161c !important;
        opacity: 1 !important;
    }

    /* Value shown after selection (BaseWeb SingleValue) */
    .stSelectbox [data-baseweb="select"] [class*="valueContainer"],
    .stSelectbox [data-baseweb="select"] [class*="singleValue"],
    .stSelectbox div[data-baseweb="select"] > div > div > div {
        color: #04161c !important;
        -webkit-text-fill-color: #04161c !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }

    .stSelectbox label p,
    .stSelectbox [data-testid="stWidgetLabel"] p {
        color: #2ee6a6 !important;
        font-weight: 700 !important;
    }

    /* Opened dropdown options stay readable too */
    ul[data-testid="stSelectboxVirtualDropdown"] li,
    ul[data-testid="stVirtualDropdown"] li {
        background-color: #fffaf0 !important;
        color: #04161c !important;
    }

    ul[data-testid="stSelectboxVirtualDropdown"] li:hover,
    ul[data-testid="stVirtualDropdown"] li:hover,
    ul[data-testid="stSelectboxVirtualDropdown"] li[aria-selected="true"],
    ul[data-testid="stVirtualDropdown"] li[aria-selected="true"] {
        background-color: #d4f7ea !important;
        color: #04161c !important;
    }

    /* Buttons — coral primary contrast */
    .stButton > button {
        background: linear-gradient(135deg, #ff7a45 0%, #e85d2c 100%) !important;
        color: #fffaf0 !important;
        border: none !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #ff8f5e 0%, #ff7a45 100%) !important;
        color: #ffffff !important;
        border: none !important;
    }

    .stDownloadButton > button {
        background: var(--surface-raised) !important;
        color: var(--accent) !important;
        border: 2px solid var(--accent) !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #031218 0%, #0a2832 100%) !important;
        border-right: 2px solid var(--border-soft);
    }

    [data-testid="stSidebar"] * {
        color: var(--text) !important;
    }

    [data-testid="stSidebar"] .stButton > button {
        background: var(--surface) !important;
        color: var(--accent) !important;
        border: 1px solid var(--border-soft) !important;
    }

    .stAlert {
        border-radius: 12px !important;
        border: 2px solid var(--border-soft) !important;
        background: var(--surface) !important;
    }

    .stat-badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 8px;
        background: var(--bg-deep);
        border: 1px solid var(--border-soft);
        color: var(--accent) !important;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 10px;
    }

    /* Translation panels — clear separation from page */
    .output-panel {
        background: var(--bg-deep);
        border: 2px solid var(--border-soft);
        border-radius: 12px;
        padding: 16px 18px;
        min-height: 100px;
        margin-bottom: 14px;
    }

    .output-panel.native {
        border-color: var(--accent);
    }

    .output-panel.roman {
        border-color: var(--accent-warm);
    }

    .output-label {
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--accent) !important;
        margin-bottom: 10px;
    }

    .output-panel.roman .output-label {
        color: var(--accent-warm) !important;
    }

    .output-text {
        font-size: 1.2rem;
        line-height: 1.7;
        color: var(--text) !important;
        white-space: pre-wrap;
        word-break: break-word;
        font-weight: 500;
    }

    .output-text.translit {
        color: var(--translit) !important;
        font-style: italic;
        font-size: 1.1rem;
        font-weight: 500;
    }

    .output-empty {
        color: var(--text-muted) !important;
        font-style: italic;
        font-weight: 400;
    }

    /* Code / copy blocks */
    [data-testid="stCode"] pre, code {
        color: var(--text) !important;
        background: var(--bg-deep) !important;
    }

    hr {
        border-color: var(--border-soft) !important;
    }
</style>
""", unsafe_allow_html=True)

# --- LANGUAGE CONFIGURATION ---
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Telugu": "te",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Bengali": "bn",
    "Gujarati": "gu",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Arabic": "ar",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW"
}

LANGUAGES_WITH_AUTO = {"Auto Detect": "auto", **LANGUAGES}


def to_english_transliteration(text: str) -> str:
    """Romanize translated text into English (Latin) script."""
    if not text or not text.strip():
        return ""
    romanized = unidecode(text).strip()
    # If already Latin (e.g. Spanish/French), unidecode returns nearly the same
    return romanized


# --- SESSION STATE INITIALIZATION ---
if "input_text" not in st.session_state:
    st.session_state.input_text = ""
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""
if "transliteration" not in st.session_state:
    st.session_state.transliteration = ""
if "src_lang" not in st.session_state:
    st.session_state.src_lang = "Auto Detect"
if "tgt_lang" not in st.session_state:
    st.session_state.tgt_lang = "Spanish"
if "history" not in st.session_state:
    st.session_state.history = []


# --- CALLBACK FUNCTIONS ---
def swap_languages():
    src = st.session_state.src_lang
    tgt = st.session_state.tgt_lang

    if src == "Auto Detect":
        st.toast("⚠️ Cannot swap when source is 'Auto Detect'!", icon="⚠️")
        return

    st.session_state.src_lang = tgt
    st.session_state.tgt_lang = src

    temp_text = st.session_state.input_text
    st.session_state.input_text = st.session_state.translated_text
    st.session_state.translated_text = temp_text
    st.session_state.transliteration = to_english_transliteration(temp_text)
    st.toast("🔄 Languages and text swapped!", icon="🔄")


def clear_fields():
    st.session_state.input_text = ""
    st.session_state.translated_text = ""
    st.session_state.transliteration = ""
    st.toast("🧹 Input cleared!", icon="🧹")


def load_history_entry(entry):
    st.session_state.src_lang = entry["src_lang"]
    st.session_state.tgt_lang = entry["tgt_lang"]
    st.session_state.input_text = entry["input_text"]
    st.session_state.translated_text = entry["translated_text"]
    st.session_state.transliteration = entry.get(
        "transliteration",
        to_english_transliteration(entry["translated_text"])
    )
    st.toast("📜 History translation restored!", icon="📜")


# --- HEADER SECTION ---
st.markdown("""
<div class="header-container">
    <div class="brand-mark">
        <div class="brand-glyph">V</div>
    </div>
    <div class="main-title">Voxora</div>
    <div class="brand-underline"></div>
    <div class="brand-tag">Translate · Hear · Remember</div>
    <div class="sub-title">Cross languages in one clean flow — neural translation, English transliteration, and voice playback without the clutter.</div>
    <div class="feature-row">
        <div class="feature-chip"><span>●</span>20+ languages</div>
        <div class="feature-chip"><span>●</span>Auto-detect</div>
        <div class="feature-chip"><span>●</span>Live transliteration</div>
        <div class="feature-chip"><span>●</span>Voice playback</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- SIDEBAR (HISTORY) ---
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-name">Voxora</div>
        <p class="sidebar-brand-sub">Your session trail</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### Translation History")
    st.markdown("Click any item below to restore the translation.")

    if not st.session_state.history:
        st.info("No translations in this session yet.")
    else:
        for idx, entry in enumerate(st.session_state.history):
            button_label = f"({entry['timestamp']}) {entry['src_lang']} ➡️ {entry['tgt_lang']}\n{entry['input_text'][:25]}..."
            if st.button(button_label, key=f"hist_btn_{idx}", use_container_width=True):
                load_history_entry(entry)
                st.rerun()

        st.markdown("---")
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.history = []
            st.toast("History cleared!", icon="🗑️")
            st.rerun()

# --- MAIN INTERFACE LAYOUT ---
col_lang1, col_swap, col_lang2 = st.columns([5, 1, 5])

with col_lang1:
    st.selectbox(
        "Source Language",
        options=list(LANGUAGES_WITH_AUTO.keys()),
        key="src_lang"
    )

with col_swap:
    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)
    st.button(
        "🔄",
        on_click=swap_languages,
        use_container_width=True,
        help="Swap Source and Target Languages"
    )

with col_lang2:
    st.selectbox(
        "Target Language",
        options=list(LANGUAGES.keys()),
        key="tgt_lang"
    )

# Force high-contrast color on the SELECTED language text (not the open menu)
components.html(
    """
    <script>
    (function () {
      const SELECTED_TEXT = "#04161c";
      const SELECTED_BG = "#fffaf0";

      function paintSelectedLanguage() {
        const doc = window.parent.document;
        const boxes = doc.querySelectorAll(
          '.st-key-src_lang [data-baseweb="select"], .st-key-tgt_lang [data-baseweb="select"], .stSelectbox [data-baseweb="select"]'
        );
        boxes.forEach((sel) => {
          const shell = sel.firstElementChild;
          if (shell) {
            shell.style.setProperty("background-color", SELECTED_BG, "important");
            shell.style.setProperty("color", SELECTED_TEXT, "important");
            shell.style.setProperty("-webkit-text-fill-color", SELECTED_TEXT, "important");
            shell.style.setProperty("border", "2px solid #2ee6a6", "important");
            shell.style.setProperty("border-radius", "10px", "important");
          }
          sel.querySelectorAll("div, span, p, input").forEach((el) => {
            el.style.setProperty("color", SELECTED_TEXT, "important");
            el.style.setProperty("-webkit-text-fill-color", SELECTED_TEXT, "important");
            el.style.setProperty("font-weight", "700", "important");
          });
          sel.querySelectorAll("svg").forEach((svg) => {
            svg.style.setProperty("fill", SELECTED_TEXT, "important");
            svg.style.setProperty("color", SELECTED_TEXT, "important");
          });
        });
      }

      paintSelectedLanguage();
      const doc = window.parent.document;
      const obs = new MutationObserver(paintSelectedLanguage);
      obs.observe(doc.body, { childList: true, subtree: true, characterData: true });
      setTimeout(paintSelectedLanguage, 100);
      setTimeout(paintSelectedLanguage, 400);
      setTimeout(paintSelectedLanguage, 1000);
    })();
    </script>
    """,
    height=0,
)

# Text Areas for Input and Translation
col_text1, col_text2 = st.columns(2)

with col_text1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    input_text = st.text_area(
        "Text to Translate",
        key="input_text",
        height=250,
        placeholder="Type or paste your text here..."
    )

    char_in = len(input_text)
    words_in = len(input_text.split()) if input_text.strip() else 0
    st.markdown(
        f'<span class="stat-badge">Characters: {char_in}</span>'
        f'<span class="stat-badge">Words: {words_in}</span>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

with col_text2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("**Translation Output**")

    translated = st.session_state.translated_text
    translit = st.session_state.transliteration

    if translated:
        safe_translated = html.escape(translated)
        safe_translit = html.escape(translit) if translit else ""

        # Native-script / target-language translation
        st.markdown(
            f"""
            <div class="output-panel native">
                <div class="output-label">Translated ({html.escape(st.session_state.tgt_lang)})</div>
                <div class="output-text">{safe_translated}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # English transliteration (romanization)
        if translit and translit != translated:
            st.markdown(
                f"""
                <div class="output-panel roman">
                    <div class="output-label">English Transliteration</div>
                    <div class="output-text translit">{safe_translit}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        elif translit:
            # Latin-script languages: still show as pronunciation/reading guide
            st.markdown(
                f"""
                <div class="output-panel roman">
                    <div class="output-label">English Reading (Latin)</div>
                    <div class="output-text translit">{safe_translit}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.markdown(
            """
            <div class="output-panel">
                <div class="output-text output-empty">Translation will appear here...</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    char_out = len(translated)
    words_out = len(translated.split()) if translated.strip() else 0
    st.markdown(
        f'<span class="stat-badge">Characters: {char_out}</span>'
        f'<span class="stat-badge">Words: {words_out}</span>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

# Action Buttons
st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
col_btn1, col_btn2, col_btn3 = st.columns([4, 1, 1])

with col_btn1:
    translate_trigger = st.button("🚀 Translate Text", use_container_width=True)

with col_btn2:
    st.button("🧹 Clear All", on_click=clear_fields, use_container_width=True)

with col_btn3:
    download_payload = ""
    if st.session_state.translated_text:
        download_payload = (
            f"Translation ({st.session_state.tgt_lang}):\n"
            f"{st.session_state.translated_text}\n\n"
            f"English Transliteration:\n"
            f"{st.session_state.transliteration}"
        )

    st.download_button(
        label="📥 Download TXT",
        data=download_payload,
        file_name=f"voxora_translation_{st.session_state.tgt_lang.lower().replace(' ', '_')}.txt",
        mime="text/plain",
        use_container_width=True,
        disabled=not st.session_state.translated_text
    )

# --- TRANSLATION RUNTIME LOGIC ---
if translate_trigger:
    if not input_text.strip():
        st.warning("⚠️ Translation cannot proceed because the input field is empty.")

    elif (
        st.session_state.src_lang == st.session_state.tgt_lang
        and st.session_state.src_lang != "Auto Detect"
    ):
        st.warning("⚠️ Source language and target language are identical. Please select different languages.")

    else:
        src_code = LANGUAGES_WITH_AUTO[st.session_state.src_lang]
        tgt_code = LANGUAGES[st.session_state.tgt_lang]

        try:
            with st.spinner("🔄 Contacting neural translation services... Please wait."):
                translator = GoogleTranslator(source=src_code, target=tgt_code)
                result = translator.translate(input_text)

                if not result:
                    st.error("❌ Translation returned an empty response. Try revising your text.")
                else:
                    romanized = to_english_transliteration(result)
                    st.session_state.translated_text = result
                    st.session_state.transliteration = romanized

                    now_str = datetime.datetime.now().strftime("%H:%M")
                    new_history = {
                        "src_lang": st.session_state.src_lang,
                        "tgt_lang": st.session_state.tgt_lang,
                        "input_text": input_text,
                        "translated_text": result,
                        "transliteration": romanized,
                        "timestamp": now_str
                    }
                    st.session_state.history.insert(0, new_history)
                    st.session_state.history = st.session_state.history[:10]

                    st.toast("✅ Translation completed successfully!", icon="✅")
                    st.rerun()

        except Exception as e:
            st.error(f"❌ NMT Service Error: Could not complete translation. ({str(e)})")

# --- TEXT-TO-SPEECH & COPY PANEL ---
if st.session_state.translated_text:
    st.markdown("---")
    col_tts, col_copy = st.columns([1, 1])

    with col_tts:
        st.markdown("### 🔊 Text-To-Speech Playback")
        try:
            tgt_code = LANGUAGES[st.session_state.tgt_lang]
            tts_lang = tgt_code.split('-')[0]

            with st.spinner("Generating speech synthesis..."):
                tts = gTTS(text=st.session_state.translated_text, lang=tts_lang)
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                audio_bytes = fp.getvalue()
                st.audio(audio_bytes, format="audio/mp3")
        except Exception:
            st.info("ℹ️ TTS audio playback is not supported for this language code or device connection.")

    with col_copy:
        st.markdown("### 📋 Copy Translation")
        st.code(st.session_state.translated_text, language="")
        if st.session_state.transliteration:
            st.markdown("**Transliteration**")
            st.code(st.session_state.transliteration, language="")

# --- FOOTER ---
st.markdown("""
<div class="app-footer">
    <strong>Voxora</strong> · Language Translator
</div>
""", unsafe_allow_html=True)
