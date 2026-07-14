import sqlite3

def get_connection():

    return sqlite3.connect(
        "netra.db",
        check_same_thread=False
    )


conn = get_connection()

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS assessments(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    transcript TEXT,

    duration REAL,

    word_count INTEGER,

    wpm REAL,

    speaking_pace TEXT,

    pause_score REAL,

    fillers TEXT,

    eye_contact REAL,

    blink_rate REAL,

    head_orientation TEXT,

    engagement_score REAL,

    presence INTEGER,

    deep_listening INTEGER,

    observations TEXT
)
""")

conn.commit()
conn.close()