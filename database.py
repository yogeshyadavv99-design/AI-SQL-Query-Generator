import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).with_name("students.db")


# Function to create database
def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    # Enable foreign keys
    cursor.execute("PRAGMA foreign_keys = ON")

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

    # Insert sample students
    cursor.execute("SELECT COUNT(*) FROM students")

    if cursor.fetchone()[0] == 0:

        students = [
            (1, "Rahul", "CSE", 21),
            (2, "Aman", "ECE", 22),
            (3, "Priya", "CSE", 20),
            (4, "Neha", "IT", 21),
            (5, "Arjun", "CSE", 23)
        ]

        cursor.executemany(
            "INSERT INTO students VALUES (?, ?, ?, ?)",
            students
        )

    # Insert sample courses
    cursor.execute("SELECT COUNT(*) FROM courses")

    if cursor.fetchone()[0] == 0:

        courses = [
            (101, "Python"),
            (102, "Machine Learning"),
            (103, "Database Management")
        ]

        cursor.executemany(
            "INSERT INTO courses VALUES (?, ?)",
            courses
        )

    # Insert sample enrollments
    cursor.execute("SELECT COUNT(*) FROM enrollments")

    if cursor.fetchone()[0] == 0:

        enrollments = [
            (1, 1, 101, 90),
            (2, 2, 102, 85),
            (3, 3, 101, 95),
            (4, 4, 103, 88),
            (5, 5, 102, 92)
        ]

        cursor.executemany(
            "INSERT INTO enrollments VALUES (?, ?, ?, ?)",
            enrollments
        )

    conn.commit()
    conn.close()

    print("Database created successfully!")
    print("Students, Courses and Enrollments tables created.")


# Function to display database tables
def display_tables():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    tables = ["students", "courses", "enrollments"]

    for table in tables:

        print(f"\n--- {table.upper()} TABLE ---")

        cursor.execute(f"SELECT * FROM {table}")

        rows = cursor.fetchall()

        for row in rows:
            print(row)

    conn.close()


# Run the program
if __name__ == "__main__":

    create_database()

    display_tables()