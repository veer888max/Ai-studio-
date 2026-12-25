import streamlit as st
from pathlib import Path
from app.trends import get_trends
from app.ideas import create_original_meme
from app.render import render_vertical

ROOT = Path(__file__).parent
CLIPS = ROOT / "assets" / "clips"
OUT = ROOT / "output"
CLIPS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="AI-Shorts Studio", page_icon="🎬", layout="centered")
st.title("🎬 AI-Shorts Studio")
st.caption("Free-first • Original meme Shorts • Preview before publishing")

with st.expander("🔥 Trend ideas (India)", expanded=True):
    if st.button("Refresh trends"):
        st.session_state.trends, st.session_state.trend_error = get_trends()
    if "trends" not in st.session_state:
        st.session_state.trends, st.session_state.trend_error = get_trends()
    if st.session_state.trends:
        selected = st.selectbox("Choose a trend idea", st.session_state.trends)
    else:
        selected = ""
        st.info("Trend feed unavailable right now. Enter a topic manually below.")
    if st.session_state.get("trend_error"):
        st.caption("Feed error: " + str(st.session_state.trend_error))

topic = st.text_input("Topic / trend", value=selected, placeholder="e.g. exam season, Monday mood")
style = st.selectbox("Meme style", ["Relatable Hinglish", "Expectation vs Reality", "Hot take"])
script = create_original_meme(topic, style)
st.text_area("Original meme script (edit freely)", value=script, height=170, key="script")

videos = sorted([p for p in CLIPS.iterdir() if p.suffix.lower() in {".mp4", ".mov", ".mkv", ".webm"}])
if not videos:
    st.warning("Add a video you own or are licensed to use in assets/clips/ first.")
else:
    clip = st.selectbox("Select your source clip", videos, format_func=lambda p: p.name)
    caption = st.text_input("On-screen caption", value=(topic[:90] if topic else "POV: relatable moment 😂"))
    if st.button("Render 9:16 preview", type="primary"):
        target = OUT / (clip.stem + "_short.mp4")
        try:
            result = render_vertical(clip, caption, target)
            st.success(f"Preview rendered: {result.name}")
            st.video(str(result))
        except Exception as e:
            st.error(str(e))

st.divider()
st.markdown("**Safety & rights:** Use original, owned, or licensed clips. This starter does not scrape creator videos or auto-publish.")
