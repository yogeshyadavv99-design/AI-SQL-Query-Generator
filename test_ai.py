from ai_engine import generate_sql

schema = """
Table: students
student_id INTEGER
name TEXT
department TEXT
age INTEGER
"""

question = "Show all students belonging to CSE department"

sql = generate_sql(question, schema)

print("\nGenerated SQL:")
print(sql)