import os
import sys
import httpx
import warnings
warnings.filterwarnings("ignore")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GROQ_API_KEY, GROQ_MODEL

from groq import Groq

client = Groq(
    api_key=GROQ_API_KEY,
    http_client=httpx.Client(verify=False)
)

def generate_final_response(
    user_query: str,
    knowledge_response: str = "",
    db_response: str = "",
    category: str = "BOTH"
) -> str:

    context_parts = []
    if knowledge_response:
        context_parts.append(f"Company Knowledge:\n{knowledge_response}")
    if db_response:
        context_parts.append(f"Customer Database Info:\n{db_response}")

    context = "\n\n".join(context_parts)

    prompt = f"""You are a friendly and professional customer support agent for TechSupport Solutions.

Using the information below, write a clear, empathetic, and helpful response to the customer.

Guidelines:
- Be warm and professional
- Address the customer's concern directly
- If you have their data, personalize the response
- Keep it concise but complete
- End with an offer to help further

Available Information:
{context}

Customer Query: {user_query}

Your Response:"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    # Test with combined context
    query = "I am Alice, what are my recent orders and what is the return policy?"

    knowledge = "You can return products within 30 days of delivery. Refunds processed in 5-7 business days."
    db_info = "name: Alice Johnson, product: Laptop Pro X, amount: 1299.99, status: Delivered\nname: Alice Johnson, product: Wireless Mouse, amount: 29.99, status: Delivered"

    print(f"❓ Query: {query}")
    print(f"\n💬 Final Response:")
    print(generate_final_response(query, knowledge, db_info, "BOTH"))
    print("-" * 50)