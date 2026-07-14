# assessment.py
# Professional NETRA Assessment page template.
# Merge this with your existing services/modules if names differ.

import time
import streamlit as st
import av
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

from modules.facial_analysis import detect_faces
from modules import facial_metrics
from modules.voice_analysis import word_count, words_per_minute, detect_fillers
from modules.scoring import calculate_scores
from services.audio_recorder import start_recording, stop_recording
from services.whisper_service import transcribe_audio
from services.groq_service import generate_observations
from database.assessment_repository import save_assessment

st.set_page_config(page_title="NETRA Assessment", page_icon="🎥", layout="wide")

if "running" not in st.session_state:
    st.session_state.running=False
if "start_time" not in st.session_state:
    st.session_state.start_time=None

class FaceProcessor(VideoProcessorBase):
    def recv(self, frame):
        img=frame.to_ndarray(format="bgr24")
        img,_=detect_faces(img)
        return av.VideoFrame.from_ndarray(img,format="bgr24")

st.title("🎥 NETRA Assessment")
st.caption("Complete your interview while AI analyzes voice and facial behaviour.")

with st.container(border=True):
    st.subheader("Instructions")
    st.markdown("""
- Allow camera and microphone access.
- Sit in a well-lit, quiet environment.
- Keep your face visible.
- Speak naturally and confidently.
- Click **Stop Assessment** only after finishing.
""")

progress = 50 if st.session_state.running else 0
st.progress(progress)

c1,c2=st.columns(2)
with c1:
    start=st.button("▶ Start Assessment",use_container_width=True,disabled=st.session_state.running)
with c2:
    stop=st.button("■ Stop Assessment",use_container_width=True,disabled=not st.session_state.running)

if start:
    st.session_state.running=True
    st.session_state.start_time=time.time()
    start_recording()
    st.rerun()

if st.session_state.running:
    elapsed=int(time.time()-st.session_state.start_time)
    m,s=divmod(elapsed,60)
    st.success(f"🟢 Recording... {m:02d}:{s:02d}")
else:
    st.info("Ready to start.")

st.subheader("📷 Live Camera")
webrtc_streamer(
    key="assessment",
    video_processor_factory=FaceProcessor,
    media_stream_constraints={"video":True,"audio":False}
)

if stop:
    st.session_state.running=False
    with st.spinner("Analyzing interview..."):
        audio_path=stop_recording()
        transcript,duration=transcribe_audio(audio_path)
        wc=word_count(transcript)
        wpm=words_per_minute(transcript,duration)
        fillers=detect_fillers(transcript)
        pace="Normal"
        if wpm<100: pace="Slow"
        elif wpm>160: pace="Fast"

        scores=calculate_scores(
            wpm,
            facial_metrics.eye_contact,
            facial_metrics.blink_rate
        )

        observations=generate_observations(
            transcript,
            facial_metrics.eye_contact,
            facial_metrics.blink_rate,
            facial_metrics.head_orientation,
            facial_metrics.engagement_score,
            wpm,
            fillers
        )

        save_assessment({
            "transcript":transcript,
            "duration":duration,
            "word_count":wc,
            "wpm":wpm,
            "speaking_pace":pace,
            "pause_score":0,
            "fillers":fillers,
            "eye_contact":facial_metrics.eye_contact,
            "blink_rate":facial_metrics.blink_rate,
            "head_orientation":facial_metrics.head_orientation,
            "engagement_score":facial_metrics.engagement_score,
            "presence":scores["presence"],
            "deep_listening":scores["deep_listening"],
            "observations":observations
        })
    st.balloons()
    st.success("Assessment completed successfully.")
    st.info("Open the Assessment Report page to view your complete AI report.")
