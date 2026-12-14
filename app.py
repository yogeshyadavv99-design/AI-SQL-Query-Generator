import streamlit as st

from ai_engine import generate_sql
from query_executor import execute_sql_query
from database import get_database_schema


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🤖",
    layout="wide"
)


# ---------------------------------------
# SESSION STATE
# ---------------------------------------

if "generated_sql" not in st.session_state:
    st.session_state.generated_sql = ""

if "query_results" not in st.session_state:
    st.session_state.query_results = None

if "query_message" not in st.session_state:
    st.session_state.query_message = ""

if "question" not in st.session_state:
    st.session_state.question = ""


# ---------------------------------------
# APPLICATION HEADER
# ---------------------------------------

st.title("🤖 AI SQL Query Generator")

st.write(
    "Convert natural language questions into SQL queries "
    "using Artificial Intelligence."
)

st.divider()


# ---------------------------------------
# SIDEBAR
# ---------------------------------------

with st.sidebar:

    st.header("⚙️ Project Information")

    st.write("**AI Model:** Qwen 2.5 Coder 3B")

    st.write("**AI Framework:** Ollama")

    st.write("**Database:** SQLite")

    st.write("**Interface:** Streamlit")

    st.write("**Language:** Python")

    st.divider()

    st.subheader("📚 Database Schema")

    try:

        schema = get_database_schema()

        st.code(schema, language="sql")

    except Exception as error:

        st.error(f"Unable to load database schema: {error}")


# ---------------------------------------
# NATURAL LANGUAGE INPUT
# ---------------------------------------

st.subheader("💬 Ask Your Question")

question = st.text_area(
    "Enter your question in English:",
    value=st.session_state.question,
    placeholder="Example: Show all students from CSE department",
    height=120
)

# ---------------------------------------
# GENERATE SQL BUTTON
# ---------------------------------------

if st.button("🚀 Generate SQL", use_container_width=True):

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        with st.spinner("AI is generating your SQL query..."):

            result = generate_sql(question)

        if result.startswith("ERROR:"):

            st.error(result)

            st.session_state.generated_sql = ""

        else:

            st.session_state.question = question

            st.session_state.generated_sql = result

            st.session_state.query_results = None

            st.session_state.query_message = ""

            st.success("SQL query generated successfully!")


# ---------------------------------------
# DISPLAY GENERATED SQL
# ---------------------------------------

if st.session_state.generated_sql:

    st.divider()

    st.subheader("📝 Generated SQL Query")

    st.session_state.generated_sql = st.text_area(
        "You can review or edit the SQL query before execution:",
        value=st.session_state.generated_sql,
        height=150,
        key="sql_editor"
    )

    # -----------------------------------
    # EXECUTE SQL BUTTON
    # -----------------------------------

    if st.button("▶️ Execute Query", use_container_width=True):

        with st.spinner("Executing SQL query..."):

            results, message = execute_sql_query(
                st.session_state.generated_sql
            )

        st.session_state.query_results = results

        st.session_state.query_message = message


# ---------------------------------------
# DISPLAY QUERY RESULTS
# ---------------------------------------

if st.session_state.query_message:

    st.divider()

    st.subheader("📊 Query Results")

    if st.session_state.query_results is not None:

        st.success(st.session_state.query_message)

        results = st.session_state.query_results

        if not results.empty:

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.write(
                f"**Total records found:** {len(results)}"
            )

            # Download results as CSV

            csv_data = results.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download Results as CSV",
                data=csv_data,
                file_name="query_results.csv",
                mime="text/csv"
            )

        else:

            st.info("The query executed successfully, but no records were found.")

    else:

        st.error(st.session_state.query_message)


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.divider()

st.caption(
    "AI SQL Query Generator | Built using Python, "
    "Streamlit, Ollama, Qwen 2.5 Coder and SQLite"
)