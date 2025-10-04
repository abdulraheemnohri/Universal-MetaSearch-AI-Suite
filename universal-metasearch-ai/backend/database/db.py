import sqlite3
import os

# Build an absolute path to the database file
# This ensures it works regardless of where the script is run from
DB_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_FILE = os.path.join(DB_DIR, "results.db")

def get_db_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """Creates the necessary database tables if they don't already exist."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS search_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        query TEXT NOT NULL,
        engine TEXT NOT NULL,
        title TEXT,
        url TEXT UNIQUE,
        snippet TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def initialize_database():
    """Initializes the database by creating tables."""
    # Ensure the directory exists
    os.makedirs(DB_DIR, exist_ok=True)
    print(f"Initializing database at {DATABASE_FILE}...")
    create_tables()
    print("Database initialized.")

if __name__ == "__main__":
    initialize_database()