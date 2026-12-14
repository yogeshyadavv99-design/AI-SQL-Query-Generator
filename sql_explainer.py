import ollama

MODEL_NAME = "qwen2.5-coder:3b"


def explain_sql(query):

    if not query or not query.strip():
        return "ERROR: SQL query is empty."

    system_prompt = """
You are an expert SQL teacher.

Your task is to explain SQL queries in simple English
for college students and beginners.

Follow this structure:

1. Overall Purpose:
   Explain what the complete query does.

2. Step-by-Step Explanation:
   Explain each important SQL clause.

3. Tables Used:
   Identify the tables involved.

4. Final Output:
   Explain what kind of result the query returns.

Rules:
- Use simple English.
- Be technically accurate.
- Do not modify the original SQL.
- Do not invent database columns or tables.
- Keep the explanation clear and organized.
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
                    "content": f"Explain this SQL query:\n\n{query}"
                }
            ],
            options={
                "temperature": 0
            }
        )

        explanation = response["message"]["content"].strip()

        return explanation

    except Exception as error:

        return f"ERROR: {str(error)}"


if __name__ == "__main__":

    test_query = """
    SELECT s.name
    FROM students s
    JOIN enrollments e
    ON s.student_id = e.student_id
    JOIN courses c
    ON e.course_id = c.course_id
    WHERE c.course_name = 'Machine Learning';
    """

    print("\n========== SQL EXPLANATION ==========\n")

    result = explain_sql(test_query)

    print(result)

    print("\n========== EXPLANATION COMPLETE ==========\n")