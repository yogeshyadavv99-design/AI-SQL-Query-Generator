import sqlglot
from sqlglot import exp


ALLOWED_STATEMENTS = (exp.Select, exp.Union)


def validate_sql(query):

    if not query or not query.strip():
        return False, "SQL query is empty."

    try:

        # Parse SQL using SQLite dialect
        parsed_queries = sqlglot.parse(
            query,
            read="sqlite"
        )

        # Prevent multiple SQL statements
        if len(parsed_queries) != 1:
            return False, "Multiple SQL statements are not allowed."

        parsed = parsed_queries[0]

        if parsed is None:
            return False, "Invalid SQL query."

        # Allow only SELECT and UNION-based SELECT queries
        if not isinstance(parsed, ALLOWED_STATEMENTS):
            return False, "Only SELECT queries are allowed."

        # Block dangerous SQL functions
        dangerous_functions = {
            "load_extension",
            "readfile",
            "writefile"
        }

        for node in parsed.walk():

            if isinstance(node, exp.Anonymous):

                function_name = node.name.lower()

                if function_name in dangerous_functions:
                    return False, (
                        f"Function '{function_name}' is not allowed."
                    )

        return True, "SQL query is valid and read-only."

    except Exception as error:

        return False, f"Invalid SQL syntax: {str(error)}"


if __name__ == "__main__":

    test_queries = [

        "SELECT * FROM students",

        "SELECT * FROM students WHERE department = 'CSE'",

        "DELETE FROM students",

        "UPDATE students SET age = 25",

        "DROP TABLE students",

        "INSERT INTO students VALUES (6, 'Test', 'CSE', 20)",

        "SELECT * FROM students; DROP TABLE students",

        "INVALID SQL QUERY"

    ]

    print("\n========== SQL SECURITY TESTING ==========\n")

    for query in test_queries:

        valid, message = validate_sql(query)

        print("Query:", query)
        print("Status:", "ALLOWED" if valid else "BLOCKED")
        print("Message:", message)
        print("-" * 60)

    print("\n========== TESTING COMPLETE ==========\n")