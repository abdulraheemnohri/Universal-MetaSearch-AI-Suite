import sqlite3
from database.db import get_db_connection
from typing import Dict, Any

def save_result(query: str, engine: str, result: Dict[str, Any]):
    """
    Saves a single search result to the database.
    Ignores results if the URL is already present to avoid duplicates.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO search_results (query, engine, title, url, snippet)
            VALUES (?, ?, ?, ?, ?)
        """, (query, engine, result.get('title'), result.get('url'), result.get('snippet')))
        conn.commit()
    except sqlite3.IntegrityError:
        # This typically means the URL already exists (due to the UNIQUE constraint)
        print(f"URL already exists, skipping: {result.get('url')}")
    except Exception as e:
        print(f"Failed to save result: {e}")
    finally:
        conn.close()