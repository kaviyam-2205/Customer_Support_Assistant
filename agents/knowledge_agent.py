import os
import sys
import httpx
import warnings
warnings.filterwarnings("ignore")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GROQ_API_KEY, GROQ_MODEL
from utils.rag_pipeline import search_documents

from groq import Groq

client = Groq(
    api_key=GROQ_API_KEY,
    http_client=httpx.Client(verify=False)
)

def get_knowledge_response(user_query: str, keywords: str = "") -> str:
    search_query = keywords if keywords else user_query
    context = search_documents(search_query, k=3)

    prompt = f"""You are a knowledgeable customer support agent for TechSupport Solutions.

Use the following company information to answer the customer's question accurately.
If the answer is not in the context, say "I don't have specific information about that."

Company Information:
{context}

Customer Question: {user_query}

Provide a clear, helpful, and friendly response:"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    test_queries = [
        "What is your return policy?",
        "What are your support hours?",
        "Tell me about the Laptop Pro X"
    ]

    for query in test_queries:
        print(f"\n❓ Query: {query}")
        print(f"💬 Response: {get_knowledge_response(query)}")
        print("-" * 50)