import re

FILLER_WORDS = [
    "um",
    "uh",
    "like",
    "you know",
    "actually",
    "basically"
]


def word_count(text):

    return len(text.split())


def words_per_minute(text, duration):

    if duration <= 0:
        return 0

    return round(
        word_count(text) /
        (duration / 60),
        2
    )


def detect_fillers(text):

    text = text.lower()

    result = {}

    for word in FILLER_WORDS:

        result[word] = len(
            re.findall(
                r"\b" + re.escape(word) + r"\b",
                text
            )
        )

    return result


def speaking_pace(wpm):

    if wpm < 100:
        return "Slow"

    elif wpm <= 160:
        return "Normal"

    return "Fast"


def pause_score(duration, words):

    if words == 0:
        return 0

    expected = words / 2

    pauses = max(
        duration - expected,
        0
    )

    return round(pauses, 2)