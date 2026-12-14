import sqlite3
import pandas as pd

from pathlib import Path
from sql_validator import validate_sql


DB_NAME = Path(__file__).resolve().parent / "database.db"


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

        # Step 3: Enforce SQLite read-only mode
        connection.execute("PRAGMA query_only = ON")

        # Step 4: Execute SQL and return DataFrame
        dataframe = pd.read_sql_query(
            query,
            connection
        )

        return dataframe, "Query executed successfully."

    except Exception as error:

        return None, f"Database execution error: {str(error)}"

    finally:

        if connection:
            connection.close()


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
        """

    ]

    print("\n========== DATABASE QUERY EXECUTION ==========\n")

    for query in test_queries:

        print("SQL Query:")
        print(query)

        result, message = execute_sql_query(query)

        print("\nStatus:", message)

        if result is not None:

            print("\nQuery Results:")
            print(result.to_string(index=False))

        print("\n" + "=" * 60)

    print("\n========== EXECUTION COMPLETE ==========\n")