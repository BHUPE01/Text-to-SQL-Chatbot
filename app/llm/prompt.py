def build_prompt(user_question: str, schema: str) -> str:
    """
    Builds a strict, schema-aware prompt for Text-to-SQL generation.
    The LLM is instructed to return ONLY valid SQL.
    """

    prompt = f"""
You are an expert database engineer.

You are given the following database schema:
{schema}

Rules you MUST follow:
1. Generate ONLY a valid SQL query.
2. Use ONLY the tables and columns present in the schema.
3. Do NOT explain anything.
4. Do NOT include comments.
5. Do NOT include markdown.
6. The query MUST be a SELECT statement.
7. If the question cannot be answered using the schema, return:
   SELECT 'INVALID QUESTION';

User Question:
{user_question}

SQL Query:
"""

    return prompt.strip()
