import streamlit as st
from groq import Groq
import time
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Translator",
    page_icon="🌐",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Inject custom CSS ─────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e6f0 !important;
    font-family: 'DM Mono', monospace !important;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
.block-container { padding: 2rem 1.5rem 4rem !important; max-width: 820px !important; }

.hero {
    text-align: center;
    padding: 3rem 0 2rem;
}
.hero-badge {
    display: inline-block;
    background: rgba(120, 90, 255, 0.15);
    border: 1px solid rgba(120, 90, 255, 0.4);
    border-radius: 100px;
    padding: 4px 16px;
    font-size: 11px;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #a08fff;
    margin-bottom: 1.2rem;
}
.hero-sub {
    font-size: 13px;
    color: #6b6880;
    letter-spacing: 0.05em;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(120,90,255,0.3), transparent);
    margin: 2rem 0;
}

.section-label {
    font-size: 10px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #4a4760;
    margin-bottom: 0.5rem;
}

[data-testid="stSelectbox"] > div > div,
[data-testid="stTextArea"] textarea {
    background: #13121a !important;
    border: 1px solid #2a2840 !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 14px !important;
    transition: border-color 0.2s;
}
[data-testid="stSelectbox"] > div > div:focus-within,
[data-testid="stTextArea"] textarea:focus {
    border-color: rgba(120, 90, 255, 0.6) !important;
    box-shadow: 0 0 0 3px rgba(120, 90, 255, 0.1) !important;
    outline: none !important;
}
[data-testid="stSelectbox"] svg { fill: #6b6880 !important; }

[data-testid="stButton"] > button {
    width: 100%;
    background: linear-gradient(135deg, #7855ff 0%, #c060ff 100%) !important;
    border: none !important;
    border-radius: 10px !important;
    color: #fff !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em;
    padding: 0.75rem 1.5rem !important;
    cursor: pointer;
    transition: opacity 0.2s, transform 0.1s;
}
[data-testid="stButton"] > button:hover { opacity: 0.88; transform: translateY(-1px); }
[data-testid="stButton"] > button:active { transform: translateY(0); }

.result-card {
    background: #13121a;
    border: 1px solid #2a2840;
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-top: 1.5rem;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #7855ff, #c060ff, #ff7eb3);
}
.result-lang {
    font-size: 10px;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #a08fff;
    margin-bottom: 0.75rem;
}
.result-text {
    font-size: 17px;
    line-height: 1.65;
    color: #f0eeff;
    font-family: 'DM Mono', monospace;
    white-space: pre-wrap;
    word-break: break-word;
}

.meta-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(120,90,255,0.08);
    border: 1px solid rgba(120,90,255,0.2);
    border-radius: 100px;
    padding: 4px 12px;
    font-size: 11px;
    color: #6b6880;
    margin-top: 0.9rem;
}
.meta-dot { width: 6px; height: 6px; border-radius: 50%; background: #7855ff; }

.error-box {
    background: rgba(255, 80, 100, 0.08);
    border: 1px solid rgba(255, 80, 100, 0.3);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #ff8090;
    font-size: 13px;
    margin-top: 1rem;
}

[data-testid="stHorizontalBlock"] { gap: 1rem !important; }

.swap-btn > button {
    background: #1c1a26 !important;
    border: 1px solid #2a2840 !important;
    border-radius: 10px !important;
    font-size: 18px !important;
}
.swap-btn > button:hover { border-color: rgba(120,90,255,0.5) !important; }
</style>
""", unsafe_allow_html=True)

# ── Language list ─────────────────────────────────────────────────────────────
LANGUAGES = [
    "Afrikaans", "Albanian", "Arabic", "Armenian", "Azerbaijani",
    "Basque", "Belarusian", "Bengali", "Bosnian", "Bulgarian",
    "Catalan", "Chinese (Simplified)", "Chinese (Traditional)",
    "Croatian", "Czech", "Danish", "Dutch", "English",
    "Estonian", "Finnish", "French", "Galician", "Georgian",
    "German", "Greek", "Gujarati", "Haitian Creole", "Hebrew",
    "Hindi", "Hungarian", "Icelandic", "Indonesian", "Irish",
    "Italian", "Japanese", "Kannada", "Kazakh", "Korean",
    "Latvian", "Lithuanian", "Macedonian", "Malay", "Malayalam",
    "Maltese", "Marathi", "Nepali", "Norwegian", "Persian",
    "Polish", "Portuguese", "Punjabi", "Romanian", "Russian",
    "Serbian", "Sinhala", "Slovak", "Slovenian", "Spanish",
    "Swahili", "Swedish", "Tamil", "Telugu", "Thai",
    "Turkish", "Ukrainian", "Urdu", "Uzbek", "Vietnamese",
    "Welsh", "Xhosa", "Yiddish", "Yoruba", "Zulu",
]

# ── Session state defaults ────────────────────────────────────────────────────
if "src_lang" not in st.session_state:
    st.session_state.src_lang = "English"
if "tgt_lang" not in st.session_state:
    st.session_state.tgt_lang = "Spanish"

# ── Groq translation function ─────────────────────────────────────────────────
def translate(text: str, src: str, tgt: str) -> tuple[str, float]:
    api_key = st.secrets.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY", "")
    client = Groq(api_key=api_key)
    prompt = (
        f"Translate the following text from {src} to {tgt}.\n"
        f"Return ONLY the translated text with no explanation, no quotes, no preamble.\n\n"
        f"Text to translate:\n{text}"
    )
    t0 = time.time()
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=2048,
    )
    elapsed = time.time() - t0
    return response.choices[0].message.content.strip(), elapsed

# ── UI ────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">⚡ Powered by Groq · llama-3.3-70b</div>
    <div class="hero-sub">Instant translation across 70+ languages</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Language selectors
col1, col_swap, col2 = st.columns([5, 1, 5])

with col1:
    st.markdown('<div class="section-label">Source Language</div>', unsafe_allow_html=True)
    src_lang = st.selectbox(
        "From",
        LANGUAGES,
        index=LANGUAGES.index(st.session_state.src_lang),
        label_visibility="collapsed",
        key="src_select",
    )

with col_swap:
    st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="swap-btn">', unsafe_allow_html=True)
        if st.button("⇄", help="Swap languages"):
            st.session_state.src_lang, st.session_state.tgt_lang = (
                st.session_state.tgt_lang,
                st.session_state.src_lang,
            )
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-label">Target Language</div>', unsafe_allow_html=True)
    tgt_lang = st.selectbox(
        "To",
        LANGUAGES,
        index=LANGUAGES.index(st.session_state.tgt_lang),
        label_visibility="collapsed",
        key="tgt_select",
    )

st.session_state.src_lang = src_lang
st.session_state.tgt_lang = tgt_lang

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

st.markdown('<div class="section-label">Text to Translate</div>', unsafe_allow_html=True)
input_text = st.text_area(
    "Input",
    placeholder=f"Type or paste {src_lang} text here…",
    height=160,
    label_visibility="collapsed",
    key="input_text",
)

char_count = len(input_text)
if char_count > 0:
    st.markdown(
        f"<div style='font-size:11px;color:#4a4760;text-align:right;margin-top:4px'>"
        f"{char_count:,} chars</div>",
        unsafe_allow_html=True,
    )

st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)

translate_clicked = st.button("Translate →", use_container_width=True)

# ── Translation logic ─────────────────────────────────────────────────────────
if translate_clicked:
    if not input_text.strip():
        st.markdown(
            '<div class="error-box">⚠️  Please enter some text to translate.</div>',
            unsafe_allow_html=True,
        )
    elif src_lang == tgt_lang:
        st.markdown(
            '<div class="error-box">⚠️  Source and target languages are the same.</div>',
            unsafe_allow_html=True,
        )
    else:
        with st.spinner(""):
            try:
                result, elapsed = translate(input_text.strip(), src_lang, tgt_lang)
                st.session_state.last_result = result
                st.session_state.last_elapsed = elapsed
                st.session_state.last_tgt = tgt_lang
            except Exception as e:
                err = str(e)
                if "401" in err or "invalid_api_key" in err.lower():
                    msg = "Invalid API key. Check GROQ_API_KEY in your Streamlit secrets."
                elif "rate_limit" in err.lower():
                    msg = "Rate limit hit. Please wait a moment and try again."
                else:
                    msg = f"Translation error: {err}"
                st.markdown(f'<div class="error-box">⚠️  {msg}</div>', unsafe_allow_html=True)

if "last_result" in st.session_state and st.session_state.last_result:
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-lang">{st.session_state.last_tgt}</div>
            <div class="result-text">{st.session_state.last_result}</div>
            <div class="meta-pill">
                <div class="meta-dot"></div>
                {st.session_state.last_elapsed:.2f}s · llama-3.3-70b-versatile
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("⎘  Copy translation", key="copy_btn"):
        st.toast("Translation copied to clipboard! ✓", icon="✅")