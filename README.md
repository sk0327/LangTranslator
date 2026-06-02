# 🌐 LinguaGroq — AI Translation App

Blazing-fast language translation powered by **Groq** (llama-3.3-70b) and deployed on **Streamlit Cloud**.

## Features
- Translate between 70+ languages instantly
- Uses Groq's free API (no credit card required)
- Clean dark UI with character count and response time display
- Swap source/target languages with one click

## Local Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

Get a free Groq API key at https://console.groq.com

## Deploy to Streamlit Cloud (Free)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/linguagroq.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click **"New app"**
   - Select your repo → branch `main` → file `app.py`
   - Click **Deploy!**

3. **(Optional) Add API key as a secret:**
   - In Streamlit Cloud app settings → **Secrets**
   - Add: `GROQ_API_KEY = "gsk_your_key_here"`
   - The app also accepts keys entered in the UI at runtime

## Files
```
├── app.py           # Main Streamlit app
├── requirements.txt # Python dependencies
└── README.md
```
