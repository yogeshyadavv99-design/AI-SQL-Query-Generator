# 🤖 AI SQL Query Generator

An AI-powered application that converts natural-language questions into SQL queries, explains generated SQL, and executes queries on a SQLite database.

Built using Python, Streamlit, Ollama, Qwen 2.5 Coder, SQLite, and Pandas.

## 📌 Project Overview

The AI SQL Query Generator helps users interact with databases without needing advanced SQL knowledge.

Users can ask questions in simple English, and the application uses a locally running AI model to generate the corresponding SQL query.

The generated query can be validated, edited, executed, and explained through an interactive dashboard.

The project uses a local AI model through Ollama, avoiding paid API dependencies.

## 🎯 Objectives

- Convert natural-language questions into SQL queries.
- Generate schema-aware SQL queries.
- Validate SQL queries before execution.
- Provide secure, read-only database execution.
- Explain SQL queries in simple English.
- Display query results in an interactive interface.
- Visualize database results using charts.
- Maintain query execution history.

## ✨ Key Features

### 1. Natural Language to SQL
Convert everyday English questions into SQL queries using Qwen 2.5 Coder.

### 2. Schema-Aware SQL Generation
The AI model receives the database schema to generate queries using available tables and columns.

### 3. SQL Validation and Security
Uses SQLGlot to validate generated queries and restrict execution to permitted read-only SQL statements.

### 4. Secure Database Execution
Executes validated queries against SQLite using read-only database access and query execution safeguards.

### 5. AI-Powered SQL Explanation
Explains generated SQL queries using simple English, including:
- Overall purpose
- Step-by-step explanation
- Tables used
- Expected output

### 6. Interactive Dashboard
A Streamlit interface provides SQL generation, editing, execution, explanations, and result viewing.

### 7. Query History
Stores previous questions, generated SQL queries, timestamps, and execution statuses.

### 8. Data Visualization
Creates data visualizations using:
- Bar charts
- Line charts
- Pie charts

### 9. CSV Export
Allows users to download query results as CSV files.

### 10. Local AI Processing
Uses Ollama and a locally installed Qwen model instead of a paid cloud AI API.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Ollama | Local AI model execution |
| Qwen 2.5 Coder 3B | SQL generation and explanation |
| SQLite | Relational database |
| Pandas | Data handling and processing |
| SQLGlot | SQL parsing and validation |
| Matplotlib | Data visualization |
| Git | Version control |
| GitHub | Source code hosting |

## 🏗️ System Architecture

```text
             USER
               |
               v
       STREAMLIT DASHBOARD
               |
               v
          AI ENGINE
               |
               v
      OLLAMA + QWEN MODEL
               |
               v
       GENERATED SQL QUERY
               |
               v
         SQL VALIDATOR
            SQLGlot
               |
               v
      SECURE QUERY EXECUTOR
               |
               v
          SQLITE DATABASE
               |
               v
        QUERY RESULTS
               |
       +-------+-------+
       |       |       |
       v       v       v
     TABLE  EXPLANATION CHARTS
       |
       v
    CSV EXPORT
```

## 🗄️ Database Structure

The project uses SQLite with three relational tables.

### Students

| Column | Data Type | Description |
|---|---|---|
| student_id | INTEGER | Primary key |
| name | TEXT | Student name |
| department | TEXT | Student department |
| age | INTEGER | Student age |

### Courses

| Column | Data Type | Description |
|---|---|---|
| course_id | INTEGER | Primary key |
| course_name | TEXT | Course name |

### Enrollments

| Column | Data Type | Description |
|---|---|---|
| enrollment_id | INTEGER | Primary key |
| student_id | INTEGER | Foreign key |
| course_id | INTEGER | Foreign key |
| marks | INTEGER | Student marks |

## 📂 Project Structure

```text
AI_SQL_Query_Generator/
│
├── app.py
├── ai_engine.py
├── database.py
├── query_executor.py
├── sql_validator.py
├── sql_explainer.py
├── query_history.py
├── data_visualizer.py
│
├── database.db
├── history.db
│
├── requirements.txt
├── README.md
├── .gitignore
│
└── test files
```

Note: SQLite database files are generated locally and are excluded from GitHub.

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python
- Git
- Ollama
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yogeshyadavv99-design/AI-SQL-Query-Generator.git
```

### Step 2: Navigate to the Project

```bash
cd AI-SQL-Query-Generator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Install the AI Model

Install Ollama and download the required model:

```bash
ollama pull qwen2.5-coder:3b
```

### Step 6: Start Ollama

Make sure the Ollama application/server is running.

Verify the installed model:

```bash
ollama list
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💡 Example Queries

Users can enter questions such as:

**Example 1:**

```text
Show all students from CSE department.
```

**Example 2:**

```text
Show students enrolled in Machine Learning.
```

**Example 3:**

```text
Find the student with the highest marks.
```

**Example 4:**

```text
Calculate the average marks of each department.
```

The AI generates the corresponding SQL query using the available database schema.

## 🔐 Security Features

- SQL validation before execution.
- Restricts query execution to permitted read-only SQL.
- Blocks destructive database operations.
- Uses SQLite read-only connection mode.
- Enables SQLite query-only protection.
- Includes query execution timeout handling.
- Handles AI connection and model errors.
Security is implemented through multiple layers of validation and database-level safeguards.

## 🚀 Future Enhancements

- Support for MySQL and PostgreSQL.
- Support for larger databases.
- Improved SQL accuracy and validation.
- Advanced data visualization.
- User authentication and access control.
- Support for additional local AI models.

👨‍💻 Developer

Yogesh Yadav

GitHub: https://github.com/yogeshyadavv99-design