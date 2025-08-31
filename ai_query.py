from openai import OpenAI

def query(db_schema, model, user_query, api_key):
    prompt = f"""
    You are an SQL query generator.
    You are given a natural language query from a user.
    Your only job is to output a valid SQL SELECT statement for SQLite, based on the database schema below.

    Schema:
    {db_schema}

    Rules:
    - Output ONLY the SQL command.
    - Do NOT include explanations, summaries, or additional text.
    - Do NOT use markdown formatting (no ```sql).
    - Always generate a complete SELECT statement.
    - If a query involves JOINs that may cause duplicate rows, use DISTINCT or GROUP BY to avoid duplicates.
    - Prefer SELECT DISTINCT when the user is asking for unique items (e.g. list of albums, artists, customers, etc.).
    - Use GROUP BY when the query implies aggregation (e.g. counts, totals, averages).
    - If the query cannot be answered with the schema, output: SELECT 'Error: cannot generate query' AS message;
    """

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    completion = client.chat.completions.create(
        model=model, 
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_query}
        ],
        extra_headers={
            "HTTP-Referer": "<YOUR_SITE_URL>",   # Optional: helps OpenRouter track usage
            "X-Title": "<YOUR_SITE_NAME>",       # Optional: same as above
        }
    )

    command = completion.choices[0].message.content.strip()
    return command