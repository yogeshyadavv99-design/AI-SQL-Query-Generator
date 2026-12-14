import ollama
import re

from database import get_database_schema


MODEL_NAME = "qwen2.5-coder:3b"


def generate_sql(question):

    # Retrieve actual database schema
    schema = get_database_schema()

    if not schema or "No tables found" in schema:
        return "ERROR: Database schema is unavailable."

    # System instructions for AI
    system_prompt = f"""
You are an expert SQLite SQL query generator.

Your task is to convert natural language questions into valid SQLite SQL queries.

DATABASE SCHEMA:

{schema}

STRICT RULES:

1. Generate SQL only.
2. Use only tables and columns present in the schema.
3. Use correct JOIN conditions.
4. Use SQLite-compatible SQL syntax.
5. Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE or other data-modifying statements.
6. Only generate SELECT or WITH queries.
7. Do not include markdown formatting.
8. Do not explain the query.
9. Do not invent table or column names.

Return only the SQL query.
"""

    try:

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            options={
                "temperature": 0
            }
        )

        sql_query = response["message"]["content"].strip()

        # Remove markdown formatting if generated
        sql_query = re.sub(
            r"^```(?:sql)?\s*",
            "",
            sql_query,
            flags=re.IGNORECASE
        )

        sql_query = re.sub(
            r"\s*```$",
            "",
            sql_query
        )

        return sql_query.strip()

    except Exception as error:

        return f"ERROR: {str(error)}"