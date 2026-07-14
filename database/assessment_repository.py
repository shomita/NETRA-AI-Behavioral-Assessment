from database.db import get_connection
import json

def save_assessment(data):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO assessments(

            transcript,
            duration,
            word_count,
            wpm,
            speaking_pace,
            pause_score,
            fillers,

            eye_contact,
            blink_rate,
            head_orientation,
            engagement_score,

            presence,
            deep_listening,

            observations

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,

        (

            data["transcript"],

            data["duration"],

            data["word_count"],

            data["wpm"],

            data["speaking_pace"],

            data["pause_score"],

            json.dumps(
                data["fillers"]
            ),

            data["eye_contact"],

            data["blink_rate"],

            data["head_orientation"],

            data["engagement_score"],

            data["presence"],

            data["deep_listening"],

            json.dumps(
                data["observations"]
            )
        )
    )

    conn.commit()

    conn.close()