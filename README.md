## 📝 Natural Language to SQL Queries – GenAI Mini-Project

### 📌 Project Description
---------------------------------------------------------------------------------------------
This mini-project is part of the BeCode BootCamp’s GenAI exercises and focuses on building a system that converts natural language questions into SQL queries and executes them on a database using Python.

The goal is to create a proof-of-concept LLM-assisted SQL assistant, capable of:

* Understanding plain English requests.

* Generating correct SQL queries dynamically.

* Returning both the query and the results from the database.

This exercise helps develop practical skills in integrating LLMs with databases, Python programming, and structured data handling.

### 🗂️ Folder Structure
---------------------------------------------------------------------------------------------

    genai_sql_project/
    │
    ├─ genai_sql.py         # Python script that handles NL-to-SQL conversion
    ├─ requirements.txt     # Project dependencies (e.g., OpenAI/Gemini SDK, sqlite3)
    ├─ data  # Example SQLite database used for testing
    ├─ .venv/               # Python virtual environment
    └─ README.md            # Project documentation


### 🧠 Learning Objectives
---------------------------------------------------------------------------------------------

* Understand how LLMs (GenAI/Gemini 2.5) can translate natural language into SQL queries.

* Explore a database schema and generate queries programmatically.

* Process and display query results in Python.

* Learn to design prompt templates for LLMs that work with specific database schemas.

* Test the system with multiple queries to ensure reliability.

### 🎯 Mission Objectives
---------------------------------------------------------------------------------------------

* Load a predefined SQLite database and explore its schema.

* Design prompt templates for the LLM:

"You are a SQL assistant. Given a database schema and a natural language request, write the correct SQL query to answer it. Only use the given schema."


* Connect Python to the database, execute the generated queries, and return results.

* Test the system with at least 5 different natural language queries.

* Ensure no queries are hardcoded; all must come from the LLM output.


### 🔍 Methodology
---------------------------------------------------------------------------------------------

1️⃣ Database Preparation

* Load the SQLite database and inspect its tables and relationships.

* Identify relevant fields for querying.

2️⃣ LLM Prompting

* Create prompt templates that include the database schema and user query.

* Send prompts to Gemini 2.5 (or a test LLM) and retrieve the SQL query.

3️⃣ SQL Execution in Python

* Parse the SQL output from the LLM.

* Execute the query safely using Python’s sqlite3 library.

* Return both the SQL query and the results table to the user.

4️⃣ Testing

* Run at least 5 different queries covering different tables or data scenarios.

* Validate that results are correct and match the user’s natural language request.

### 📈 Current Project Status
---------------------------------------------------------------------------------------------

* Python script (genai_sql.py) implemented.

* Database connection working with SQLite.

* Prompt template for LLM correctly generates SQL queries.

* Query execution logic implemented, returning results to the user.

* Tested with multiple example queries.

### 🧪 Learning Outcomes
---------------------------------------------------------------------------------------------

* Practical experience integrating LLMs with databases.

* Understanding how to generate dynamic SQL from natural language.

* Skills in Python database handling and result processing.

* Knowledge of prompt engineering for GenAI applications.

* Foundation for more advanced GenAI projects, such as RAG systems or full pipeline deployment.

### ⏱️ Timeline
---------------------------------------------------------------------------------------------
Project completed over 1–2 days as part of the GenAI one-day mini-projects:

* Database exploration and setup

* LLM prompt template design

* Python script development for query execution

* Testing with multiple natural language queries

* Documentation of workflow and results

### ✅ Conclusion
---------------------------------------------------------------------------------------------
This mini-project demonstrates a working Natural Language to SQL system using Python and GenAI. It provides hands-on experience with LLM integration, prompt engineering, database querying, and Python execution, serving as a foundation for more complex AI-assisted data applications.