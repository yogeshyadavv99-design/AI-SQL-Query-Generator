import sqlite3
from pathlib import Path
from datetime import datetime

HISTORY_DB = Path(__file__).resolve().parent / "history.db"


def get_history_connection():
    connection = sqlite3.connect(HISTORY_DB)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_history():
    connection = get_history_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            sql_query TEXT NOT NULL,
            status TEXT DEFAULT 'Generated',
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_query(question, sql_query):
    initialize_history()

    connection = get_history_connection()

    created_at = datetime.now().strftime(
        "%d-%m-%Y %I:%M:%S %p"
    )

    cursor = connection.execute("""
        INSERT INTO query_history
        (question, sql_query, status, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        question,
        sql_query,
        "Generated",
        created_at
    ))

    query_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return query_id


def update_query_status(query_id, status):
    connection = get_history_connection()

    connection.execute("""
        UPDATE query_history
        SET status = ?
        WHERE id = ?
    """, (status, query_id))

    connection.commit()
    connection.close()


def get_query_history():
    initialize_history()

    connection = get_history_connection()

    history = connection.execute("""
        SELECT *
        FROM query_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return history


def delete_query(query_id):
    connection = get_history_connection()

    connection.execute("""
        DELETE FROM query_history
        WHERE id = ?
    """, (query_id,))

    connection.commit()
    connection.close()