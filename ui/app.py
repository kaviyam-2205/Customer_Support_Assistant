import os
import sys
import warnings
warnings.filterwarnings("ignore")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from main_pipeline import run_pipeline

# ─── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="TechSupport Assistant",
    page_icon="🤖",
    layout="wide"
)

# ─── Custom CSS ────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .agent-card {
        background: #f0f9ff;
        border-left: 4px solid #3b82f6;
        padding: 10px 15px;
        border-radius: 5px;
        margin: 5px 0;
        font-size: 14px;
    }
    .response-box {
        background: #f0fdf4;
        border-left: 4px solid #22c55e;
        padding: 15px;
        border-radius: 8px;
        margin-top: 10px;
    }
    .score-badge {
        background: #3b82f6;
        color: white;
        padding: 3px 10px;
        border-radius: 20px;
        font-weight: bold;
    }
    .chat-user {
        background: #dbeafe;
        padding: 10px 15px;
        border-radius: 15px 15px 5px 15px;
        margin: 5px 0;
        text-align: right;
    }
    .chat-bot {
        background: #f1f5f9;
        padding: 10px 15px;
        border-radius: 15px 15px 15px 5px;
        margin: 5px 0;
    }
</style>
""", unsafe_allow_html=True)

# ─── Header ────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🤖 TechSupport AI Assistant</h1>
    <p>Powered by Multi-Agent AI | RAG + Database Intelligence</p>
</div>
""", unsafe_allow_html=True)

# ─── Session State ─────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "agent_logs" not in st.session_state:
    st.session_state.agent_logs = []

# ─── Layout ────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Chat")

    # Chat history
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
            st.info("👋 Hi! I'm your TechSupport Assistant. Ask me anything about orders, returns, warranties, or your account!")
        else:
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(f'<div class="chat-user">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chat-bot">🤖 {msg["content"]}</div>', unsafe_allow_html=True)

    st.divider()

    # Input
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_input(
            "Your Question:",
            placeholder="e.g. What is Alice's order status? or What is the return policy?"
        )
        col_btn1, col_btn2 = st.columns([1, 5])
        with col_btn1:
            submitted = st.form_submit_button("Send 🚀", use_container_width=True)
        with col_btn2:
            clear = st.form_submit_button("Clear Chat 🗑️", use_container_width=True)

    if clear:
        st.session_state.chat_history = []
        st.session_state.agent_logs = []
        st.rerun()

    if submitted and user_input.strip():
        # Add user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        # Run pipeline with log capture
        logs = []

        with st.spinner("🤖 Agents are working..."):
            import io
            from contextlib import redirect_stdout

            # Capture pipeline logs
            from agents.classifier_agent import classify_query
            from agents.knowledge_agent import get_knowledge_response
            from agents.database_agent import get_database_response, format_db_results
            from agents.response_agent import generate_final_response
            from agents.review_agent import review_response

            # Step 1
            classification = classify_query(user_input)
            category = classification["category"]
            keywords = classification["keywords"]
            logs.append(("🤖 Classifier Agent", f"Category: {category} | Keywords: {keywords}"))

            # Step 2
            knowledge_response = ""
            if category in ["FAQ", "BOTH"]:
                knowledge_response = get_knowledge_response(user_input, keywords)
                logs.append(("📚 Knowledge Agent", "✅ Retrieved relevant company knowledge"))

            # Step 3
            db_response_text = ""
            if category in ["DATABASE", "BOTH"]:
                db_data = get_database_response(user_input)
                db_response_text = format_db_results(db_data)
                logs.append(("🗄️ Database Agent", f"✅ SQL executed successfully"))

            # Step 4
            draft = generate_final_response(user_input, knowledge_response, db_response_text, category)
            logs.append(("✍️ Response Agent", "✅ Draft response generated"))

            # Step 5
            review = review_response(user_input, draft)
            logs.append(("🔍 Review Agent", f"Score: {review['score']}/10 | Status: {review['status']} | {review['feedback']}"))

            final_answer = review["final_response"]

        # Add bot response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": final_answer
        })

        # Save logs
        st.session_state.agent_logs = logs

        st.rerun()

with col2:
    st.subheader("🧠 Agent Activity")

    if st.session_state.agent_logs:
        for agent_name, log_msg in st.session_state.agent_logs:
            st.markdown(f"""
            <div class="agent-card">
                <strong>{agent_name}</strong><br>
                <small>{log_msg}</small>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="agent-card">
            <strong>🤖 Classifier Agent</strong><br><small>Waiting...</small>
        </div>
        <div class="agent-card">
            <strong>📚 Knowledge Agent</strong><br><small>Waiting...</small>
        </div>
        <div class="agent-card">
            <strong>🗄️ Database Agent</strong><br><small>Waiting...</small>
        </div>
        <div class="agent-card">
            <strong>✍️ Response Agent</strong><br><small>Waiting...</small>
        </div>
        <div class="agent-card">
            <strong>🔍 Review Agent</strong><br><small>Waiting...</small>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("💡 Try These Queries")
    sample_queries = [
        "What is your return policy?",
        "Show Alice's orders",
        "What are open tickets?",
        "Tell me about Laptop Pro X",
        "I am Bob, what is my plan?",
        "What are support hours?"
    ]
    for q in sample_queries:
        st.code(q, language=None)