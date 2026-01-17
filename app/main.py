import os
from dotenv import load_dotenv

# Load .env BEFORE importing anything that uses the API key
load_dotenv()

# Optional: check if key is loaded
print("OPENAI_API_KEY =", os.getenv("OPENAI_API_KEY"))

import streamlit as st
from app.llm.client import generate_sql
from app.db.schema import get_db_schema
from app.db.database import execute_sql
from app.security.sql_guard import is_safe_sql
from app.utils.logger import log_event

st.set_page_config(page_title="Text to SQL Chatbot", layout="wide")

st.title("Text to SQL Chatbot")
st.write("Ask questions in plain English. The system will generate SQL and execute it safely.")

# Load schema once
schema = get_db_schema()

question = st.text_input("Enter your question")

if st.button("Generate SQL"):
    if not question.strip():
        st.error("Please enter a valid question.")
    else:
        with st.spinner("Generating SQL..."):
            try:
                sql_query = generate_sql(question, schema)

                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                if not is_safe_sql(sql_query):
                    st.error("Unsafe SQL detected. Only SELECT queries are allowed.")
                    log_event("Blocked unsafe SQL", sql_query)
                else:
                    result, columns = execute_sql(sql_query)

                    st.subheader("Query Result")
                    if result:
                        st.table([dict(zip(columns, row)) for row in result])
                    else:
                        st.info("Query executed successfully but returned no data.")

                    log_event("SQL executed successfully", sql_query)

            except Exception as e:
                st.error(f"Error: {str(e)}")
                log_event("Execution error", str(e))
