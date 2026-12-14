from ai_engine import generate_sql

print("\n========== AI SQL GENERATOR ==========\n")

question = input("Enter your question: ")

print("\nGenerating SQL using database schema...\n")

sql_query, message = generate_sql(question)

print("========== GENERATION STATUS ==========\n")
print(message)

if sql_query:
    print("\n========== GENERATED SQL ==========\n")
    print(sql_query)

print("\n========== GENERATION COMPLETE ==========\n")