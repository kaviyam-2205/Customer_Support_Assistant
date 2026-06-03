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

def review_response(user_query: str, draft_response: str) -> dict:
    prompt = f"""You are a quality assurance agent for customer support at TechSupport Solutions.

Review the draft response below and check for:
1. Accuracy — Is the information correct and relevant?
2. Tone — Is it friendly, professional, and empathetic?
3. Completeness — Does it fully address the customer's question?
4. Clarity — Is it easy to understand?

Customer Query: {user_query}

Draft Response:
{draft_response}

Respond in this exact format:
SCORE: <number from 1-10>
STATUS: <APPROVED or NEEDS_REVISION>
FEEDBACK: <one line feedback>
IMPROVED_RESPONSE: <if NEEDS_REVISION write improved version, if APPROVED write SAME>"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content.strip()

    score = 7
    status = "APPROVED"
    feedback = ""
    improved = "SAME"

    for line in result.split("\n"):
        if line.startswith("SCORE:"):
            try:
                score = int(line.replace("SCORE:", "").strip())
            except:
                score = 7
        elif line.startswith("STATUS:"):
            status = line.replace("STATUS:", "").strip()
        elif line.startswith("FEEDBACK:"):
            feedback = line.replace("FEEDBACK:", "").strip()
        elif line.startswith("IMPROVED_RESPONSE:"):
            improved = line.replace("IMPROVED_RESPONSE:", "").strip()

    final_response = draft_response if (status == "APPROVED" or improved == "SAME") else improved

    return {
        "score": score,
        "status": status,
        "feedback": feedback,
        "final_response": final_response
    }

if __name__ == "__main__":
    query = "What is your return policy?"
    draft = "You can return items. Contact us."

    print(f"❓ Query: {query}")
    print(f"📝 Draft: {draft}")
    result = review_response(query, draft)
    print(f"\n⭐ Score: {result['score']}/10")
    print(f"✅ Status: {result['status']}")
    print(f"💡 Feedback: {result['feedback']}")
    print(f"\n💬 Final Response:\n{result['final_response']}")