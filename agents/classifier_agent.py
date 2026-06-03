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

def classify_query(user_query: str) -> dict:
    prompt = f"""You are a customer support query classifier.

Analyze the customer query and classify it into one or more of these categories:
- FAQ: General questions about policies, plans, shipping, returns, warranty
- DATABASE: Questions about specific customer account, orders, tickets
- BOTH: Needs both company knowledge and customer data

Customer Query: "{user_query}"

Respond in this exact format:
CATEGORY: <FAQ or DATABASE or BOTH>
REASON: <one line explanation>
KEYWORDS: <comma separated key terms from the query>"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content
    lines = result.strip().split("\n")

    category = "BOTH"
    reason = ""
    keywords = ""

    for line in lines:
        if line.startswith("CATEGORY:"):
            category = line.replace("CATEGORY:", "").strip()
        elif line.startswith("REASON:"):
            reason = line.replace("REASON:", "").strip()
        elif line.startswith("KEYWORDS:"):
            keywords = line.replace("KEYWORDS:", "").strip()

    return {
        "category": category,
        "reason": reason,
        "keywords": keywords,
        "original_query": user_query
    }

if __name__ == "__main__":
    test_queries = [
        "What is your return policy?",
        "What is the status of my order?",
        "I am Alice and my laptop is not working, do I have warranty?"
    ]

    for query in test_queries:
        print(f"\n🔍 Query: {query}")
        result = classify_query(query)
        print(f"📌 Category: {result['category']}")
        print(f"💡 Reason: {result['reason']}")
        print(f"🔑 Keywords: {result['keywords']}")
        print("-" * 50)