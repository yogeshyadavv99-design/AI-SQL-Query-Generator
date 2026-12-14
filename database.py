import sqlite3
from pathlib import Path

# Database location
DB_NAME = Path(__file__).resolve().parent / "database.db"


def get_connection():

    connection = sqlite3.connect(DB_NAME)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Create Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            age INTEGER
        )
    """)

    # Create Courses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY,
            course_name TEXT NOT NULL
        )
    """)

    # Create Enrollments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            enrollment_id INTEGER PRIMARY KEY,
            student_id INTEGER,
            course_id INTEGER,
            marks INTEGER,

            FOREIGN KEY(student_id)
            REFERENCES students(student_id),

            FOREIGN KEY(course_id)
            REFERENCES courses(course_id)
        )
    """)

    # Insert sample students if table is empty
    cursor.execute("SELECT COUNT(*) FROM students")

    if cursor.fetchone()[0] == 0:

        cursor.executemany("""
            INSERT INTO students
            (student_id, name, department, age)
            VALUES (?, ?, ?, ?)
        """, [
            (1, "Rahul", "CSE", 21),
            (2, "Aman", "ECE", 22),
            (3, "Priya", "CSE", 20),
            (4, "Neha", "IT", 21),
            (5, "Arjun", "CSE", 23)
        ])

    # Insert sample courses if table is empty
    cursor.execute("SELECT COUNT(*) FROM courses")

    if cursor.fetchone()[0] == 0:

        cursor.executemany("""
            INSERT INTO courses
            (course_id, course_name)
            VALUES (?, ?)
        """, [
            (101, "Python"),
            (102, "Machine Learning"),
            (103, "Database Management")
        ])

    # Insert sample enrollments if table is empty
    cursor.execute("SELECT COUNT(*) FROM enrollments")

    if cursor.fetchone()[0] == 0:

        cursor.executemany("""
            INSERT INTO enrollments
            (enrollment_id, student_id, course_id, marks)
            VALUES (?, ?, ?, ?)
        """, [
            (1, 1, 101, 90),
            (2, 2, 102, 85),
            (3, 3, 101, 95),
            (4, 4, 103, 88),
            (5, 5, 102, 92)
        ])

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def get_database_schema():

    connection = get_connection()
    cursor = connection.cursor()

    schema = ""

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    if not tables:

        connection.close()
        return "No tables found in the database."

    for table in tables:

        table_name = table[0]

        schema += f"\nTABLE: {table_name}\n"

        cursor.execute(
            f"PRAGMA table_info('{table_name}')"
        )

        columns = cursor.fetchall()

        for column in columns:

            column_name = column[1]
            data_type = column[2]
            primary_key = column[5]

            schema += f"- {column_name} ({data_type})"

            if primary_key:
                schema += " PRIMARY KEY"

            schema += "\n"

        cursor.execute(
            f"PRAGMA foreign_key_list('{table_name}')"
        )

        foreign_keys = cursor.fetchall()

        for fk in cursor.fetchall() if False else []:
            pass

        for fk in foreign_keys:

            schema += (
                f"FOREIGN KEY: {fk[3]} "
                f"REFERENCES {fk[2]}({fk[4]})\n"
            )

    connection.close()

    return schema


def execute_query(query):

    connection = get_connection()

    try:

        cursor = connection.cursor()
        cursor.execute(query)

        results = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ] if cursor.description else []

        return columns, results

    finally:

        connection.close()