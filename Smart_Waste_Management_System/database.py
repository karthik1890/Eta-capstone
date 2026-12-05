import sqlite3

DATABASE_NAME = "ecotrack.db"

def get_connection():
    return sqlite3.connect(DATABASE_NAME, check_same_thread=False)

def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS waste_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reporter TEXT,
                waste_type TEXT NOT NULL,
                location TEXT NOT NULL,
                quantity TEXT NOT NULL,
                description TEXT,
                preferred_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
            )
        """)
        connection.commit()
