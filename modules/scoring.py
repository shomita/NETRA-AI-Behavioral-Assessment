def calculate_scores(
    wpm,
    eye_contact,
    blink_rate
):

    presence = 0

    if 100 <= wpm <= 160:
        presence += 2

    if eye_contact > 70:
        presence += 2

    if blink_rate < 25:
        presence += 1

    deep_listening = 0

    if eye_contact > 60:
        deep_listening += 3

    if blink_rate < 20:
        deep_listening += 2

    observations = []

    if eye_contact < 60:
        observations.append(
            "Improve eye contact"
        )

    if wpm > 180:
        observations.append(
            "Speaking too fast"
        )

    return {

        "presence":
        min(presence, 5),

        "deep_listening":
        min(deep_listening, 5),

        "observations":
        observations
    }