import sqlglot
from sqlglot import exp


ALLOWED_STATEMENTS = (exp.Select, exp.Union)

BLOCKED_OPERATIONS = {
    "Insert",
    "Update",
    "Delete",
    "Drop",
    "Create",
    "Alter",
    "TruncateTable",
    "Command",
    "Pragma",
    "Attach",
    "Detach",
    "Transaction",
    "Commit",
    "Rollback",
    "Grant",
    "Revoke",
}

DANGEROUS_FUNCTIONS = {
    "load_extension",
    "readfile",
    "writefile",
}


def validate_sql(query):

    # 1. Check empty input
    if not query or not query.strip():
        return False, "SQL query is empty."

    try:

        # 2. Parse SQL using SQLite dialect
        parsed_queries = sqlglot.parse(
            query,
            read="sqlite"
        )

        # 3. Prevent multiple SQL statements
        if len(parsed_queries) != 1:
            return False, "Multiple SQL statements are not allowed."

        parsed = parsed_queries[0]

        if parsed is None:
            return False, "Invalid SQL query."

        # 4. Allow only SELECT and UNION queries
        if not isinstance(parsed, ALLOWED_STATEMENTS):
            return False, "Only SELECT queries are allowed."

        # 5. Inspect every SQL expression
        for node in parsed.walk():

            node_type = type(node).__name__

            # Block dangerous SQL operations
            if node_type in BLOCKED_OPERATIONS:

                return False, (
                    f"Restricted SQL operation detected: {node_type}"
                )

            # Block dangerous functions
            if isinstance(node, exp.Anonymous):

                function_name = node.name.lower()

                if function_name in DANGEROUS_FUNCTIONS:

                    return False, (
                        f"Function '{function_name}' is not allowed."
                    )

            # Block SELECT INTO
            if node_type == "Into":

                return False, "SELECT INTO operations are not allowed."

        return True, "SQL query is valid and read-only."

    except Exception as error:

        return False, f"Invalid SQL syntax: {str(error)}"


# ==========================================
# SECURITY TESTING
# ==========================================

if __name__ == "__main__":

    test_queries = [

        ("SELECT * FROM students", True),

        (
            "SELECT name FROM students WHERE department = 'CSE'",
            True
        ),

        (
            "SELECT * FROM students UNION SELECT * FROM students",
            True
        ),

        ("DELETE FROM students", False),

        ("UPDATE students SET age = 25", False),

        ("DROP TABLE students", False),

        ("INSERT INTO students VALUES (6, 'Test', 'CSE', 20)", False),

        ("SELECT * FROM students; DROP TABLE students", False),

        ("INVALID SQL QUERY", False),

        ("", False),

        ("PRAGMA table_info(students)", False),

        ("ATTACH DATABASE 'test.db' AS test", False),

        ("SELECT load_extension('test')", False),

        ("SELECT readfile('test.txt')", False),

    ]

    print("\n========== ADVANCED SQL SECURITY TESTING ==========\n")

    passed = 0

    for query, expected in test_queries:

        valid, message = validate_sql(query)

        success = valid == expected

        if success:
            passed += 1

        print("Query:", query if query else "[EMPTY QUERY]")

        print(
            "Status:",
            "ALLOWED" if valid else "BLOCKED"
        )

        print("Message:", message)

        print(
            "Test:",
            "PASSED" if success else "FAILED"
        )

        print("-" * 65)

    print(f"\nTests passed: {passed}/{len(test_queries)}")

    if passed == len(test_queries):
        print("ALL SECURITY TESTS PASSED!")

    else:
        print("SOME SECURITY TESTS FAILED!")

    print("\n========== TESTING COMPLETE ==========\n")