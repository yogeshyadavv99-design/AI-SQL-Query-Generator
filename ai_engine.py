import ollama
import re

from database import get_database_schema


MODEL_NAME = "qwen2.5-coder:3b"
OLLAMA_TIMEOUT = 60


def generate_sql(question):

    # Step 1: Validate user input
    if not question or not question.strip():
        return None, "Please enter a question."

    connection = ollama.Client(
        host="http://localhost:11434",
        timeout=OLLAMA_TIMEOUT
    )

    try:

        # Step 2: Check Ollama connection
        connection.list()

        # Step 3: Get database schema
        schema = get_database_schema()

        # Step 4: Prepare AI prompt
        prompt = f"""
You are an expert SQLite SQL query generator.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

RULES:
1. Generate only valid SQLite SELECT queries.
2. You may use JOIN, GROUP BY, ORDER BY and aggregate functions.
3. Never generate INSERT, UPDATE, DELETE or DROP.
4. Use only tables and columns present in the schema.
5. Return only the SQL query.
6. Do not include explanations or markdown.

SQL QUERY:
"""

        # Step 5: Generate SQL using Ollama
        response = connection.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        sql_query = response["message"]["content"].strip()

        # Step 6: Remove markdown formatting
        sql_query = re.sub(
            r"```(?:sql)?",
            "",
            sql_query,
            flags=re.IGNORECASE
        ).replace("```", "").strip()

        # Step 7: Check empty response
        if not sql_query:
            return None, "AI returned an empty SQL response."

        # Step 8: Return generated SQL
        return sql_query, "SQL generated successfully."

    except ConnectionError:
        return None, "Unable to connect to Ollama. Please check whether Ollama is running."

    except Exception as error:

        error_message = str(error).lower()

        if "connection refused" in error_message:
            return None, "Ollama server is not running. Please start Ollama."

        if "not found" in error_message or "model" in error_message:
            return None, f"Model '{MODEL_NAME}' is unavailable. Please check your Ollama models."

        if "timeout" in error_message:
            return None, "Ollama request timed out. Please try again."

        return None, f"AI generation error: {str(error)}"


if __name__ == "__main__":

    print("\n========== AI SQL GENERATION TEST ==========\n")

    question = input("Enter your question: ")

    sql_query, message = generate_sql(question)

    print("\nStatus:", message)

    if sql_query:
        print("\nGenerated SQL:")
        print(sql_query)

    print("\n========== TESTING COMPLETE ==========\n")