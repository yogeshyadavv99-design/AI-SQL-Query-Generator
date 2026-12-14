import streamlit as st
import matplotlib.pyplot as plt

from ai_engine import generate_sql
from query_executor import execute_sql_query
from database import get_database_schema
from sql_explainer import explain_sql
from data_visualizer import create_chart

from query_history import (
    initialize_history,
    save_query,
    get_query_history,
    update_query_status,
    delete_query
)


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🤖",
    layout="wide"
)


# ---------------------------------------
# INITIALIZATION
# ---------------------------------------

initialize_history()

defaults = {
    "generated_sql": "",
    "question_input": "",
    "sql_editor": "",
    "query_id": None,
    "query_results": None,
    "query_message": "",
    "sql_explanation": ""
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ---------------------------------------
# HEADER
# ---------------------------------------

st.title("🤖 AI SQL Query Generator")

st.write(
    "Convert natural language questions into SQL "
    "queries using Artificial Intelligence."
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

        st.error(str(error))


# ---------------------------------------
# QUERY HISTORY
# ---------------------------------------

st.header("🕘 Query History")

history = get_query_history()

if not history:

    st.info("No previous queries found.")

else:

    st.write(f"Total saved queries: {len(history)}")

    for item in history:

        with st.expander(
            f"📝 {item['question']} | {item['created_at']}"
        ):

            st.write("**Generated SQL:**")

            st.code(item["sql_query"], language="sql")

            st.write(f"**Status:** {item['status']}")

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "Reuse Query",
                    key=f"reuse_{item['id']}"
                ):

                    st.session_state.question_input = item["question"]
                    st.session_state.generated_sql = item["sql_query"]
                    st.session_state.sql_editor = item["sql_query"]
                    st.session_state.query_id = item["id"]

                    st.session_state.query_results = None
                    st.session_state.query_message = ""
                    st.session_state.sql_explanation = ""

                    st.rerun()

            with col2:

                if st.button(
                    "Delete",
                    key=f"delete_{item['id']}"
                ):

                    delete_query(item["id"])

                    st.rerun()


st.divider()


# ---------------------------------------
# QUESTION INPUT
# ---------------------------------------

st.subheader("💬 Ask Your Question")

st.text_area(
    "Enter your question in English:",
    placeholder="Example: Show all students from CSE department",
    height=120,
    key="question_input"
)


# ---------------------------------------
# GENERATE SQL
# ---------------------------------------

if st.button(
    "🚀 Generate SQL",
    use_container_width=True
):

    question = st.session_state.question_input

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("AI is generating SQL..."):

            result = generate_sql(question)

        if result.startswith("ERROR:"):

            st.error(result)

        else:

            st.session_state.generated_sql = result
            st.session_state.sql_editor = result

            st.session_state.query_results = None
            st.session_state.query_message = ""
            st.session_state.sql_explanation = ""

            st.session_state.query_id = save_query(
                question,
                result
            )

            st.success("SQL generated and saved to history!")


# ---------------------------------------
# DISPLAY GENERATED SQL
# ---------------------------------------

if st.session_state.generated_sql:

    st.divider()

    st.subheader("📝 Generated SQL Query")

    st.text_area(
        "Review or edit your SQL query:",
        height=150,
        key="sql_editor"
    )

    st.session_state.generated_sql = st.session_state.sql_editor

    col1, col2 = st.columns(2)

    with col1:

        execute_button = st.button(
            "▶️ Execute Query",
            use_container_width=True
        )

    with col2:

        explain_button = st.button(
            "💡 Explain SQL",
            use_container_width=True
        )


    # -----------------------------------
    # EXECUTE QUERY
    # -----------------------------------

    if execute_button:

        with st.spinner("Executing SQL query..."):

            results, message = execute_sql_query(
                st.session_state.sql_editor
            )

        st.session_state.query_results = results
        st.session_state.query_message = message

        if st.session_state.query_id is not None:

            status = (
                "Executed Successfully"
                if results is not None
                else "Execution Failed"
            )

            update_query_status(
                st.session_state.query_id,
                status
            )


    # -----------------------------------
    # EXPLAIN SQL
    # -----------------------------------

    if explain_button:

        with st.spinner("AI is explaining your SQL query..."):

            explanation = explain_sql(
                st.session_state.sql_editor
            )

        if explanation.startswith("ERROR:"):

            st.error(explanation)

        else:

            st.session_state.sql_explanation = explanation


# ---------------------------------------
# SQL EXPLANATION
# ---------------------------------------

if st.session_state.sql_explanation:

    st.divider()

    st.subheader("💡 SQL Query Explanation")

    st.markdown(
        st.session_state.sql_explanation
    )


# ---------------------------------------
# QUERY RESULTS
# ---------------------------------------

if st.session_state.query_message:

    st.divider()

    st.subheader("📊 Query Results")

    if st.session_state.query_results is not None:

        results = st.session_state.query_results

        st.success(st.session_state.query_message)

        if not results.empty:

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.write(
                f"Total records found: {len(results)}"
            )

            # CSV DOWNLOAD

            csv_data = results.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download CSV",
                data=csv_data,
                file_name="query_results.csv",
                mime="text/csv"
            )

            # --------------------------------
            # DATA VISUALIZATION
            # --------------------------------

            numeric_columns = results.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical_columns = results.select_dtypes(
                exclude="number"
            ).columns.tolist()

            st.divider()

            st.subheader("📈 Data Visualization")

            if numeric_columns and categorical_columns:

                chart_type = st.selectbox(
                    "Choose Chart Type",
                    ["Bar Chart", "Line Chart", "Pie Chart"]
                )

                col1, col2 = st.columns(2)

                with col1:

                    x_column = st.selectbox(
                        "Select Category (X-axis)",
                        categorical_columns
                    )

                with col2:

                    y_column = st.selectbox(
                        "Select Numerical Value (Y-axis)",
                        numeric_columns
                    )

                if st.button(
                    "Generate Chart",
                    use_container_width=True
                ):

                    chart, message = create_chart(
                        results,
                        chart_type,
                        x_column,
                        y_column
                    )

                    if chart is not None:

                        st.success(message)

                        st.pyplot(chart)

                        plt.close(chart)

                    else:

                        st.warning(message)

            else:

                st.info(
                    "Charts require at least one categorical "
                    "column and one numerical column. "
                    "Try a query that returns both."
                )

        else:

            st.info(
                "Query executed successfully, but no records were found."
            )

    else:

        st.error(st.session_state.query_message)


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.divider()

st.caption(
    "AI SQL Query Generator | Python | Streamlit | "
    "Ollama | SQLite"
)