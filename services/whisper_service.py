from faster_whisper import WhisperModel

# Load model once
model = WhisperModel(
    "medium",          # use "base" if your PC is slow
    device="cpu",
    compute_type="int8"
)


def transcribe_audio(audio_path):

    segments, info = model.transcribe(
        audio_path,
        language="en",
        beam_size=5,
        vad_filter=True,
        vad_parameters=dict(
            min_silence_duration_ms=500
        ),
        condition_on_previous_text=False,
        temperature=0.0
    )

    transcript = ""

    for segment in segments:
        transcript += segment.text.strip() + " "

    return transcript.strip(), round(info.duration, 2)