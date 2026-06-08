import sqlite3

DB_PATH = "data/triage.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emails(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email_text TEXT,
        urgency TEXT,
        category TEXT,
        draft_reply TEXT,
        review_flag INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS decisions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email_id INTEGER,
        action TEXT,
        edited_reply TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_email(
    email_text,
    urgency,
    category,
    draft_reply,
    review_flag
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO emails(
        email_text,
        urgency,
        category,
        draft_reply,
        review_flag
    )
    VALUES (?, ?, ?, ?, ?)
    """,
    (
        email_text,
        urgency,
        category,
        draft_reply,
        review_flag
    ))

    conn.commit()
    conn.close()


def get_emails():
    conn = get_connection()

    rows = conn.execute(
        "SELECT * FROM emails"
    ).fetchall()

    conn.close()

    return rows


def log_decision(
    email_id,
    action,
    edited_reply
):
    conn = get_connection()

    conn.execute("""
    INSERT INTO decisions(
        email_id,
        action,
        edited_reply
    )
    VALUES (?, ?, ?)
    """,
    (
        email_id,
        action,
        edited_reply
    ))

    conn.commit()
    conn.close()