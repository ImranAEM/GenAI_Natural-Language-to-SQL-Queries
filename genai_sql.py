# ===============================
# 1. Imports
# ===============================

import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_groq import ChatGroq



# ===============================
# 2. Load environment variables
# ===============================

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found")



# ===============================
# 3. Database connection
# ===============================

db = SQLDatabase.from_uri("sqlite:///data/Chinook_Sqlite.sqlite")


print(f"Dialect:{db.dialect}")
print(f"Tables:{db.get_usable_table_names()}")
print("Schema:")
print(db.table_info)


# ===============================
# 4. Initialize Groq LLM
# ===============================

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    temperature=0
)


# ===============================
# 5. NL → SQL
# ===============================

questions = [
    "List all artists in the database.",
    "List the albums of the artist 'Queen'.",
    "Show the top 5 most expensive tracks (name and unit price).",
    "List all customers from the USA.",
    "Find the total sales per customer."
]


for question in questions:

    prompt = f"""
    You are a SQL assistant.

    Given the following SQLite database schema, write a SQL query that answers the user's question.
    Use ONLY the tables and columns provided.

    Database schema:
    {db.table_info}

    Question:
    {question}

    Rules:
    - Only output the SQL query
    - Do not include explanations
    """


    sql_query = llm.invoke(prompt).content

    # Clean up any backticks
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    print("Generated SQL:")
    print(sql_query)



    # ===============================
    # 6. Execute SQL
    # ===============================


    result = db.run(sql_query)

    print("Query result:")
    print(result)
