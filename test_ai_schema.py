from ai_engine import generate_sql


print("\n========== AI SQL GENERATOR ==========\n")

question = input("Enter your question: ")

print("\nGenerating SQL using database schema...\n")

result = generate_sql(question)

print("========== GENERATED SQL ==========\n")

print(result)

print("\n========== GENERATION COMPLETE ==========\n")