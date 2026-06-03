import os
import sys
import sqlite3
import httpx
import warnings
warnings.filterwarnings("ignore")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GROQ_API_KEY, GROQ_MODEL, DB_PATH

from groq import Groq

client = Groq(
    api_key=GROQ_API_KEY,
    http_client=httpx.Client(verify=False)
)

def query_database(sql: str) -> list:
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(sql)
        results = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        conn.close()
        return [dict(zip(columns, row)) for row in results]
    except Exception as e:
        return [{"error": str(e)}]

def generate_sql(user_query: str) -> str:
    prompt = f"""You are a SQL expert. Generate a SQLite query based on the customer question.

Database Schema:
- customers(id, name, email, phone, plan, status, joined_date)
- orders(id, customer_id, product, amount, status, order_date)
- tickets(id, customer_id, issue, priority, status, created_date)

Rules:
- Only generate SELECT queries
- Use LIKE for name searches (case insensitive)
- Always LIMIT results to 10
- Return ONLY the SQL query, nothing else

Customer Question: {user_query}

SQL Query:"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    sql = response.choices[0].message.content.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()
    return sql

def get_database_response(user_query: str) -> dict:
    sql = generate_sql(user_query)
    print(f"  🔧 Generated SQL: {sql}")
    results = query_database(sql)
    return {
        "sql": sql,
        "results": results,
        "query": user_query
    }

def format_db_results(db_response: dict) -> str:
    results = db_response.get("results", [])
    if not results:
        return "No records found in the database."
    if "error" in results[0]:
        return f"Database error: {results[0]['error']}"

    formatted = []
    for row in results:
        formatted.append(", ".join([f"{k}: {v}" for k, v in row.items()]))
    return "\n".join(formatted)

if __name__ == "__main__":
    test_queries = [
        "What are Alice's orders?",
        "Show me open tickets",
        "Which customers are on Premium plan?"
    ]

    for query in test_queries:
        print(f"\n❓ Query: {query}")
        response = get_database_response(query)
        print(f"📊 Results:")
        print(format_db_results(response))
        print("-" * 50)