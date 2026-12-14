import sqlite3
import time
import pandas as pd

from pathlib import Path
from sql_validator import validate_sql


DB_NAME = Path(__file__).resolve().parent / "database.db"

QUERY_TIMEOUT_SECONDS = 10
PROGRESS_CHECK_INTERVAL = 1000


def execute_sql_query(query):

    # Step 1: Validate SQL
    is_valid, message = validate_sql(query)

    if not is_valid:
        return None, message

    connection = None

    try:

        # Step 2: Open database in read-only mode
        database_uri = DB_NAME.as_uri() + "?mode=ro"

        connection = sqlite3.connect(
            database_uri,
            uri=True,
            timeout=5
        )

        # Step 3: Enforce read-only execution
        connection.execute("PRAGMA query_only = ON")

        # Step 4: Set a real query execution deadline
        deadline = time.monotonic() + QUERY_TIMEOUT_SECONDS

        connection.set_progress_handler(
            lambda: 1 if time.monotonic() >= deadline else 0,
            PROGRESS_CHECK_INTERVAL
        )

        # Step 5: Execute SQL
        dataframe = pd.read_sql_query(
            query,
            connection
        )

        return dataframe, "Query executed successfully."

    except sqlite3.OperationalError as error:

        if "interrupted" in str(error).lower():
            return None, f"Query execution timed out (limit: {QUERY_TIMEOUT_SECONDS} seconds)."

        return None, f"Database execution error: {str(error)}"

    except Exception as error:
        return None, f"Unexpected execution error: {str(error)}"

    finally:

        if connection is not None:
            connection.close()


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    test_queries = [

        "SELECT * FROM students",

        "SELECT name FROM students WHERE department = 'CSE'",

        """
        SELECT s.name, e.marks
        FROM students s
        JOIN enrollments e
        ON s.student_id = e.student_id
        WHERE e.marks > 85
        """,

        "DELETE FROM students",

        "SELECT * FROM nonexistent_table"

    ]

    print("\n========== SECURE DATABASE EXECUTION ==========\n")

    for query in test_queries:

        print("SQL Query:")
        print(query)

        result, message = execute_sql_query(query)

        print("\nStatus:", message)

        if result is not None:
            print("\nQuery Results:")
            print(result.to_string(index=False))

        print("\n" + "=" * 60)

    print("\n========== TESTING COMPLETE ==========\n")