# 🎯 NETRA – AI-Powered Behavioral Assessment Platform

NETRA is an AI-powered behavioral assessment platform that evaluates communication and behavioral skills using voice analysis, facial analysis, and AI-generated observations.

It combines Faster Whisper, MediaPipe, Groq LLM, and Streamlit to provide an automated interview assessment experience.

---

## 🚀 Demo Video

🎥 **Watch the complete application demo here:**



**Demo:** https://drive.google.com/file/d/1_rN3H-gWC6ZQLkeAP-ogadhXq-OzKFwm/view?usp=sharing

---

## ✨ Features

### 🎤 Voice Assessment
- Speech-to-Text using Faster Whisper
- Words Per Minute (WPM)
- Speaking Pace Analysis
- Filler Word Detection
- Voice Metrics

### 😊 Facial Assessment
- Face Detection
- Eye Contact Analysis
- Blink Rate Detection
- Head Orientation
- Engagement Score

### 🤖 AI Evaluation
- AI-generated behavioral observations using Groq LLM
- Presence Score
- Deep Listening Score
- Overall communication assessment

### 📊 Assessment Report
- Complete transcript
- Voice metrics
- Facial metrics
- AI observations
- Final behavioral scores

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Frontend | Streamlit |
| Speech-to-Text | Faster Whisper |
| Face Analysis | MediaPipe, OpenCV |
| AI Model | Groq LLM |
| Audio Recording | SoundDevice |
| Database | SQLite |
| Language | Python |

---

## 📂 Project Structure

```
NETRA/
│
├── app.py
├── database/
├── modules/
├── pages/
├── services/
├── recordings/
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/shomita/NETRA-AI-Behavioral-Assessment.git
```

Move into the project

```bash
cd NETRA-AI-Behavioral-Assessment
```

Create virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📋 Assessment Workflow

1. Open NETRA.
2. Navigate to the Assessment page.
3. Click **Start Assessment**.
4. Allow camera and microphone permissions.
5. Answer the interview questions.
6. Click **Stop Assessment**.
7. View the complete assessment report in the Results page.

---

## 📈 Assessment Metrics

### Voice Metrics

- Transcript
- Word Count
- Words Per Minute
- Speaking Pace
- Filler Words
- Pause Score

### Facial Metrics

- Eye Contact %
- Blink Rate
- Head Orientation
- Engagement Score

### AI Evaluation

- Presence Score
- Deep Listening Score
- AI-generated Observations

---

## 🔒 Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key
```

---

## 👩‍💻 Author

**Somita Sisodiya**

GitHub:
https://github.com/shomita

---

⭐ If you found this project useful, consider giving it a star!
