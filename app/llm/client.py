import os
from openai import OpenAI
from app.llm.prompt import build_prompt

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_sql(user_question: str, schema: str) -> str:
    """
    Generates SQL from natural language using an LLM.
    Returns ONLY the SQL string.
    """

    prompt = build_prompt(user_question, schema)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate SQL queries only."},
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=200
    )

    sql_query = response.choices[0].message.content.strip()
    return sql_query
