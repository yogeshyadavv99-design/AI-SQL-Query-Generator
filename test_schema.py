from database import initialize_database, get_database_schema

print("\n========== DATABASE INITIALIZATION ==========\n")

initialize_database()

print("\n========== DATABASE SCHEMA ==========\n")

schema = get_database_schema()

print(schema)

print("\n========== SCHEMA DETECTION COMPLETE ==========\n")