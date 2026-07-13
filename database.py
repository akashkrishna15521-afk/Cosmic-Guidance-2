"""
database.py
Persistence layer for Cosmic Guidance bookings.

Uses a local SQLite database (bookings.db) by default. If you later want to
write to Google Sheets instead, see the `save_booking_to_gsheet()` stub at
the bottom of this file and the notes in README.md — the calling code in
app.py only ever talks to `save_booking()`, so swapping the backend means
changing this file alone.
"""

import sqlite3
from contextlib import contextmanager
from datetime import datetime
import pandas as pd

DB_PATH = "bookings.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Create the bookings table if it doesn't already exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS bookings (
                id                 INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name          TEXT NOT NULL,
                email              TEXT NOT NULL,
                phone              TEXT,
                date_of_birth      TEXT NOT NULL,
                birth_time         TEXT NOT NULL,
                birth_location     TEXT NOT NULL,
                birth_latitude     REAL,
                birth_longitude    REAL,
                consultation_type  TEXT NOT NULL,
                notes              TEXT,
                status             TEXT DEFAULT 'New',
                created_at         TEXT NOT NULL
            )
            """
        )


def save_booking(data: dict) -> int:
    """Insert a new booking. Returns the new row's id."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO bookings (
                full_name, email, phone, date_of_birth, birth_time,
                birth_location, birth_latitude, birth_longitude,
                consultation_type, notes, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["full_name"],
                data["email"],
                data.get("phone", ""),
                data["date_of_birth"],
                data["birth_time"],
                data["birth_location"],
                data.get("birth_latitude"),
                data.get("birth_longitude"),
                data["consultation_type"],
                data.get("notes", ""),
                "New",
                datetime.utcnow().isoformat(timespec="seconds"),
            ),
        )
        return cursor.lastrowid


def get_all_bookings() -> pd.DataFrame:
    """Return every booking as a DataFrame, most recent first."""
    with get_connection() as conn:
        df = pd.read_sql_query(
            "SELECT * FROM bookings ORDER BY id DESC", conn
        )
    return df


def update_status(booking_id: int, status: str):
    with get_connection() as conn:
        conn.execute(
            "UPDATE bookings SET status = ? WHERE id = ?", (status, booking_id)
        )


def delete_booking(booking_id: int):
    with get_connection() as conn:
        conn.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))


# ---------------------------------------------------------------------------
# Optional: Google Sheets backend
# ---------------------------------------------------------------------------
# If you'd rather write bookings straight to a Google Sheet instead of
# SQLite, install `gspread` and `google-auth`, create a Google Cloud service
# account with Sheets API access, share your target sheet with the service
# account's email, and drop the JSON key file into the project as
# `gcp_credentials.json` (keep it out of version control). Then implement:
#
#   import gspread
#
#   def save_booking_to_gsheet(data: dict):
#       gc = gspread.service_account(filename="gcp_credentials.json")
#       sheet = gc.open("Cosmic Guidance Bookings").sheet1
#       sheet.append_row([
#           data["full_name"], data["email"], data.get("phone", ""),
#           data["date_of_birth"], data["birth_time"], data["birth_location"],
#           data.get("birth_latitude"), data.get("birth_longitude"),
#           data["consultation_type"], data.get("notes", ""),
#           datetime.utcnow().isoformat(timespec="seconds"),
#       ])
#
# Then call this instead of (or alongside) save_booking() in app.py.
