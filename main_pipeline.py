import os
import sys
import warnings
warnings.filterwarnings("ignore")

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.classifier_agent import classify_query
from agents.knowledge_agent import get_knowledge_response
from agents.database_agent import get_database_response, format_db_results
from agents.response_agent import generate_final_response
from agents.review_agent import review_response

def run_pipeline(user_query: str, verbose: bool = True) -> str:

    if verbose:
        print("\n" + "="*60)
        print(f"🧑 Customer Query: {user_query}")
        print("="*60)

    # Step 1: Classify
    if verbose: print("\n🤖 Step 1: Classifier Agent...")
    classification = classify_query(user_query)
    category = classification["category"]
    keywords = classification["keywords"]
    if verbose:
        print(f"  📌 Category: {category}")
        print(f"  🔑 Keywords: {keywords}")

    # Step 2: Knowledge Agent
    knowledge_response = ""
    if category in ["FAQ", "BOTH"]:
        if verbose: print("\n📚 Step 2: Knowledge Agent (RAG)...")
        knowledge_response = get_knowledge_response(user_query, keywords)
        if verbose: print(f"  ✅ Knowledge retrieved")

    # Step 3: Database Agent
    db_response_text = ""
    if category in ["DATABASE", "BOTH"]:
        if verbose: print("\n🗄️  Step 3: Database Agent...")
        db_data = get_database_response(user_query)
        db_response_text = format_db_results(db_data)
        if verbose: print(f"  ✅ Database queried")

    # Step 4: Response Agent
    if verbose: print("\n✍️  Step 4: Response Agent...")
    draft = generate_final_response(
        user_query,
        knowledge_response,
        db_response_text,
        category
    )
    if verbose: print(f"  ✅ Draft response generated")

    # Step 5: Review Agent
    if verbose: print("\n🔍 Step 5: Review Agent...")
    review = review_response(user_query, draft)
    if verbose:
        print(f"  ⭐ Score: {review['score']}/10")
        print(f"  ✅ Status: {review['status']}")
        print(f"  💡 Feedback: {review['feedback']}")

    final = review["final_response"]

    if verbose:
        print("\n" + "="*60)
        print("💬 FINAL RESPONSE:")
        print("="*60)
        print(final)
        print("="*60)

    return final

if __name__ == "__main__":
    test_queries = [
        "What is your return policy?",
        "Show me Alice's orders",
        "I am Bob, do I have any open tickets and what is the warranty policy?"
    ]

    for query in test_queries:
        run_pipeline(query)
        input("\n⏎  Press Enter for next query...")