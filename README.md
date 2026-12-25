# AI-Shorts-Studio (₹0 starter)

A free-first, mobile-friendly starter for making original Hindi/Hinglish meme Shorts and trend-inspired clips. This is a separate project; it does not modify `Shots-bot`.

## What it does
- Shows trend ideas from Google Trends RSS (availability can vary).
- Lets you enter a topic and create an original meme caption/script.
- Builds a vertical 9:16 clip from footage you own, created, or are licensed to use.
- Uses FFmpeg for rendering.
- Preview-first: publishing is intentionally not automated in this starter.

## Requirements
- Python 3.10+
- FFmpeg installed and available on PATH
- Internet access for RSS feed (optional)

## Run (Termux)
```bash
pkg update
pkg install python ffmpeg
pip install -r requirements.txt
streamlit run app.py --server.address 0.0.0.0
```
Open the Streamlit URL in your phone browser.

## Run (PC)
```bash
python -m venv .venv
# activate venv
pip install -r requirements.txt
streamlit run app.py
```

## Make a clip
1. Add your own/licensed video to `assets/clips/`.
2. Open dashboard, choose the clip, enter topic and caption.
3. Render and review the MP4 in `output/`.

## Free-tier reality
Free AI/API services have quotas and can change. This starter does not require paid APIs or API keys. RSS trends are ideas, not a guarantee of virality. Do not download/reupload other creators' clips without permission. Avoid misleading claims, impersonation, or spam uploads.

## Project structure
- `app.py` — Streamlit mobile dashboard
- `app/trends.py` — RSS trend feed reader
- `app/render.py` — FFmpeg vertical caption renderer
- `assets/clips/` — footage you own or have rights to use
- `output/` — rendered previews
