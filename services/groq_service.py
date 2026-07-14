from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_observations(
    transcript,
    eye_contact,
    blink_rate,
    head_orientation,
    engagement_score,
    wpm,
    fillers
):

    prompt = f"""
You are an expert interview evaluator.

Analyze the candidate's interview using the following data.

Transcript:
{transcript}

Voice Metrics:
- Words Per Minute: {wpm}
- Filler Words: {fillers}

Facial Metrics:
- Eye Contact: {eye_contact}%
- Blink Rate: {blink_rate}
- Head Orientation: {head_orientation}
- Engagement Score: {engagement_score}/5

Generate ONLY 5 professional observations.

Return them as plain text, one observation per line.

Do not give scores.
Do not give recommendations.
Do not use markdown.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    text = response.choices[0].message.content.strip()

    observations = [
        line.strip("-• ")
        for line in text.split("\n")
        if line.strip()
    ]

    return observations