import streamlit as st

st.set_page_config(
    page_title="NETRA",
    page_icon="🎯",
    layout="wide"
)

# -------------------------------------------------
# Custom Styling
# -------------------------------------------------

st.markdown("""
<style>

.main{
    padding-top:1rem;
}

.hero{
    background: linear-gradient(90deg,#1E3A8A,#2563EB);
    padding:35px;
    border-radius:18px;
    color:white;
}

.feature-card{
    background:#F8FAFC;
    border-radius:15px;
    padding:25px;
    border-left:6px solid #2563EB;
    box-shadow:0px 2px 10px rgba(0,0,0,0.05);
}

.step-card{
    background:#F9FAFB;
    padding:18px;
    border-radius:12px;
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# Hero Section
# -------------------------------------------------

st.markdown("""
<div class="hero">

# 🎯 NETRA

### AI-Powered Behavioral Assessment Platform

Evaluate communication skills, confidence, facial behavior and speaking patterns using Artificial Intelligence.

</div>
""", unsafe_allow_html=True)

st.write("")

# -------------------------------------------------
# About
# -------------------------------------------------

st.header("About NETRA")

st.write("""
NETRA is an intelligent interview assessment platform that analyzes a candidate's
communication and behavioral skills through **voice analysis**, **facial analysis**,
and **AI-generated observations**.

The platform automatically evaluates performance and generates a comprehensive
assessment report.
""")

st.divider()

# -------------------------------------------------
# Features
# -------------------------------------------------

st.header("Platform Features")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
<div class="feature-card">

## 🎤 Voice Assessment

✔ Speech-to-Text

✔ Speaking Pace Analysis

✔ Filler Word Detection

✔ Communication Metrics

✔ AI Behavioral Evaluation

</div>
""", unsafe_allow_html=True)

with col2:

    st.markdown("""
<div class="feature-card">

## 📷 Facial Assessment

✔ Face Detection

✔ Eye Contact Analysis

✔ Blink Detection

✔ Head Orientation

✔ Engagement Analysis

</div>
""", unsafe_allow_html=True)

st.write("")

# -------------------------------------------------
# Assessment Process
# -------------------------------------------------

st.header("Assessment Process")

step1, step2, step3 = st.columns(3)

with step1:

    st.markdown("""
<div class="step-card">

## ①

### Start Assessment

Enable your camera and microphone to begin.

</div>
""", unsafe_allow_html=True)

with step2:

    st.markdown("""
<div class="step-card">

## ②

### Complete Interview

Answer the interview questions naturally while NETRA performs real-time analysis.

</div>
""", unsafe_allow_html=True)

with step3:

    st.markdown("""
<div class="step-card">

## ③

### View Report

Review your complete behavioral assessment with AI-generated observations.

</div>
""", unsafe_allow_html=True)

st.divider()

# -------------------------------------------------
# Instructions
# -------------------------------------------------

st.header("Before You Begin")

st.success("""
✔ Camera Connected

✔ Microphone Connected

✔ Sit in a well-lit environment

✔ Keep your face visible

✔ Speak clearly and naturally
""")

st.info("""
👉 Select **🎥 Assessment** from the left sidebar to begin your interview.

After completion, open **📊 Assessment Report** to view your AI-generated analysis.
""")

st.divider()

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.markdown("""
<div class="footer">

NETRA • AI-Powered Behavioral Assessment Platform

</div>
""", unsafe_allow_html=True)