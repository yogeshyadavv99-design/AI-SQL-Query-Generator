import ollama

def generate_sql(question):

    response = ollama.chat(
        model='qwen2.5-coder:3b',
        messages=[
            {
                'role': 'system',
                'content': 'You are an expert SQL generator. Convert natural language questions into SQLite SQL queries. Return only the SQL query without explanations or markdown.'
            },
            {
                'role': 'user',
                'content': question
            }
        ]
    )

    sql_query = response['message']['content']

    return sql_query


if __name__ == "__main__":

    question = input("Enter your question: ")

    result = generate_sql(question)

    print("\nGenerated SQL Query:")
    print(result)