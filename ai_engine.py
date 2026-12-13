import ollama

MODEL = "qwen2.5-coder:3b"


def generate_sql(question, schema):

    prompt = f"""
    You are an expert SQLite SQL developer.

    DATABASE SCHEMA:
    {schema}

    USER QUESTION:
    {question}

    Instructions:
    1. Generate a valid SQLite SELECT query.
    2. Use only tables and columns from the schema.
    3. Do not generate INSERT, UPDATE or DELETE.
    4. Do not generate DROP or ALTER statements.
    5. Return only the SQL query.
    6. Do not include explanations or markdown formatting.

    SQL QUERY:
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()