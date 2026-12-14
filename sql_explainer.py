import ollama


MODEL_NAME = "qwen2.5-coder:3b"
OLLAMA_TIMEOUT = 60


def explain_sql(query):

    # Step 1: Validate SQL input
    if not query or not query.strip():
        return "ERROR: SQL query is empty."

    # Step 2: Prepare explanation instructions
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

        # Step 3: Connect to Ollama
        connection = ollama.Client(
            host="http://localhost:11434",
            timeout=OLLAMA_TIMEOUT
        )

        # Step 4: Check Ollama connection
        connection.list()

        # Step 5: Generate explanation
        response = connection.chat(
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

        # Step 6: Extract explanation
        explanation = response["message"]["content"].strip()

        # Step 7: Check empty response
        if not explanation:
            return "ERROR: AI returned an empty explanation."

        return explanation

    except ConnectionError:

        return "ERROR: Unable to connect to Ollama. Please check whether Ollama is running."

    except Exception as error:

        error_message = str(error).lower()

        if "connection refused" in error_message:
            return "ERROR: Ollama server is not running. Please start Ollama."

        if "not found" in error_message or "model" in error_message:
            return f"ERROR: Model '{MODEL_NAME}' is unavailable. Please check your Ollama models."

        if "timeout" in error_message:
            return "ERROR: Ollama request timed out. Please try again."

        return f"ERROR: SQL explanation failed: {str(error)}"


# ==========================================
# TESTING
# ==========================================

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

    print("\n========== SQL EXPLANATION TEST ==========\n")

    result = explain_sql(test_query)

    print(result)

    print("\n========== EXPLANATION TEST COMPLETE ==========\n")