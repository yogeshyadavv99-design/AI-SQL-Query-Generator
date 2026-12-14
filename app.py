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


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI SQL Query Generator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    padding-top: 1.5rem;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

.hero {
    padding: 30px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #1e3a8a, #312e81);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.metric-card {
    background: #202b3c;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
    min-height: 110px;
}

.metric-label {
    color: #cbd5e1;
    font-size: 14px;
}

.metric-value {
    color: white;
    font-size: 28px;
    font-weight: bold;
    margin-top: 8px;
}

.section-heading {
    font-size: 23px;
    font-weight: 650;
    margin-top: 15px;
    margin-bottom: 15px;
}

.stButton > button {
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
}

.stTextArea textarea {
    border-radius: 10px;
}

div[data-testid="stExpander"] {
    border-radius: 10px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

initialize_history()

defaults = {
    "question_input": "",
    "generated_sql": "",
    "sql_editor": "",
    "query_id": None,
    "query_results": None,
    "query_message": "",
    "sql_explanation": ""
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def clear_results():

    st.session_state.query_results = None
    st.session_state.query_message = ""
    st.session_state.sql_explanation = ""


def load_previous_query(item):

    st.session_state.question_input = item["question"]
    st.session_state.generated_sql = item["sql_query"]
    st.session_state.sql_editor = item["sql_query"]
    st.session_state.query_id = item["id"]

    clear_results()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 AI SQL Generator")

    st.caption("Local AI-powered SQL assistant")

    st.divider()

    st.subheader("⚙️ Technology Stack")

    st.markdown("""
    - **AI Model:** Qwen 2.5 Coder 3B
    - **AI Framework:** Ollama
    - **Database:** SQLite
    - **Frontend:** Streamlit
    - **Language:** Python
    - **Visualization:** Matplotlib
    """)

    st.divider()

    st.subheader("🗄️ Database Schema")

    try:

        schema = get_database_schema()

        st.code(schema, language="sql")

    except Exception as error:

        st.error(f"Unable to load schema: {error}")

    st.divider()

    st.caption("AI SQL Query Generator | 2026")


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">

    <h1>🤖 AI SQL Query Generator</h1>

    <p>
        Transform natural language into SQL queries.
        Generate, understand, execute and visualize
        your database queries using local AI.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# DASHBOARD METRICS
# ==========================================

history = get_query_history()

total_queries = len(history)

successful_queries = sum(
    1 for item in history
    if item["status"] == "Executed Successfully"
)

failed_queries = sum(
    1 for item in history
    if item["status"] == "Execution Failed"
)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Queries</div>
        <div class="metric-value">{total_queries}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Successful Executions</div>
        <div class="metric-value">{successful_queries}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Failed Executions</div>
        <div class="metric-value">{failed_queries}</div>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# ==========================================
# QUERY HISTORY
# ==========================================

with st.expander(
    f"🕘 Query History ({total_queries} saved queries)",
    expanded=False
):

    if not history:

        st.info("Your query history is empty.")

    else:

        for item in history:

            with st.expander(
                f"📝 {item['question']} | {item['created_at']}"
            ):

                st.markdown("**Generated SQL**")

                st.code(
                    item["sql_query"],
                    language="sql"
                )

                st.write(f"Status: {item['status']}")

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "Reuse Query",
                        key=f"reuse_{item['id']}",
                        use_container_width=True
                    ):

                        load_previous_query(item)
                        st.rerun()

                with col2:

                    if st.button(
                        "Delete",
                        key=f"delete_{item['id']}",
                        use_container_width=True
                    ):

                        delete_query(item["id"])
                        st.rerun()


st.divider()


# ==========================================
# NATURAL LANGUAGE INPUT
# ==========================================

st.markdown(
    '<div class="section-heading">💬 Ask Your Question</div>',
    unsafe_allow_html=True
)

st.write(
    "Describe what you want to retrieve from your database."
)

st.text_area(
    "Enter your question in English:",
    placeholder="Example: Find the average marks of students in each department.",
    height=110,
    key="question_input"
)


if st.button(
    "🚀 Generate SQL",
    type="primary",
    use_container_width=True
):

    question = st.session_state.question_input.strip()

    if not question:

        st.warning("Please enter a question.")

    else:

        with st.spinner("AI is generating your SQL query..."):

            sql_query, generation_message = generate_sql(question)

        if sql_query is None:

            st.error(generation_message)

        else:

            st.session_state.generated_sql = sql_query
            st.session_state.sql_editor = sql_query
            st.session_state.query_id = save_query(
                question,
                sql_query
            )

            clear_results()

            st.success(generation_message)


# ==========================================
# GENERATED SQL
# ==========================================

if st.session_state.generated_sql:

    st.divider()

    st.markdown(
        '<div class="section-heading">📝 Generated SQL Query</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Review your generated SQL. You can edit it before execution."
    )

    st.text_area(
        "SQL Editor",
        height=180,
        key="sql_editor"
    )

    col1, col2 = st.columns(2)

    with col1:

        execute_button = st.button(
            "▶️ Execute Query",
            type="primary",
            use_container_width=True
        )

    with col2:

        explain_button = st.button(
            "💡 Explain SQL",
            use_container_width=True
        )


    # ======================================
    # EXECUTE SQL
    # ======================================

    if execute_button:

        query = st.session_state.sql_editor

        with st.spinner("Executing your query..."):

            results, message = execute_sql_query(query)

        st.session_state.query_results = results
        st.session_state.query_message = message
        st.session_state.sql_explanation = ""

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

        if results is not None:

            st.success(message)

        else:

            st.error(message)


    # ======================================
    # EXPLAIN SQL
    # ======================================

    if explain_button:

        with st.spinner("AI is explaining your SQL query..."):

            explanation = explain_sql(
                st.session_state.sql_editor
            )

        if explanation.startswith("ERROR:"):

            st.error(explanation)

        else:

            st.session_state.sql_explanation = explanation


# ==========================================
# SQL EXPLANATION
# ==========================================

if st.session_state.sql_explanation:

    st.divider()

    st.markdown(
        '<div class="section-heading">💡 SQL Query Explanation</div>',
        unsafe_allow_html=True
    )

    st.markdown(st.session_state.sql_explanation)


# ==========================================
# QUERY RESULTS
# ==========================================

if st.session_state.query_message:

    st.divider()

    st.markdown(
        '<div class="section-heading">📊 Query Results</div>',
        unsafe_allow_html=True
    )

    if st.session_state.query_results is not None:

        results = st.session_state.query_results

        st.success(st.session_state.query_message)

        if not results.empty:

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.write(f"**Total records found:** {len(results)}")

            # CSV DOWNLOAD

            csv_data = results.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download Results as CSV",
                data=csv_data,
                file_name="sql_query_results.csv",
                mime="text/csv",
                use_container_width=True
            )


            # ==================================
            # DATA VISUALIZATION
            # ==================================

            st.divider()

            st.markdown(
                '<div class="section-heading">📈 Data Visualization</div>',
                unsafe_allow_html=True
            )

            numeric_columns = results.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical_columns = results.select_dtypes(
                exclude="number"
            ).columns.tolist()

            if numeric_columns and categorical_columns:

                col1, col2 = st.columns(2)

                with col1:

                    chart_type = st.selectbox(
                        "Chart Type",
                        [
                            "Bar Chart",
                            "Line Chart",
                            "Pie Chart"
                        ]
                    )

                with col2:

                    x_column = st.selectbox(
                        "Category Column",
                        categorical_columns
                    )

                y_column = st.selectbox(
                    "Numerical Column",
                    numeric_columns
                )

                if st.button(
                    "📊 Generate Visualization",
                    type="primary",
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
                    "Visualization requires at least one "
                    "categorical column and one numerical column."
                )

        else:

            st.info("The query returned no records.")

    else:

        st.error(st.session_state.query_message)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray; padding:15px;">

        <p><b>AI SQL Query Generator</b></p>

        <p>
            Built with Python | Streamlit | Ollama | SQLite
        </p>

        <p>Local AI-powered database assistant</p>

    </div>
    """,
    unsafe_allow_html=True
)