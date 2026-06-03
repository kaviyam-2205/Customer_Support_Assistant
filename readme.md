# 🤖 Enterprise Multi-Agent Customer Support Assistant

A production-grade AI customer support system built with AutoGen-style multi-agent pipeline, RAG, and Streamlit UI.

## 🏗️ Architecture
User Query → Classifier Agent → Knowledge Agent (RAG) → Database Agent → Response Agent → Review Agent → Final Answer

## 🛠️ Tech Stack
- **LLM**: Groq API (Llama 3.3 70B) — Free
- **RAG**: LangChain + FAISS + HuggingFace Embeddings
- **Database**: SQLite
- **Frontend**: Streamlit
- **Language**: Python

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/customer_support_assistant.git
cd customer_support_assistant
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file:
GROQ_API_KEY=your_groq_api_key_here

### 5. Initialize the database
```bash
python database/setup_db.py
```

### 6. Build the RAG vectorstore
```bash
python utils/rag_pipeline.py
```

### 7. Run the app
```bash
streamlit run ui/app.py
```

## 👥 Sample Queries to Test
- `What is your return policy?`
- `Show me Alice's orders`
- `I am Bob, do I have warranty on my order?`

## 📁 Project Structure
customer_support_assistant/
├── agents/          ← 5 AI agents
├── data/            ← Company documents
├── database/        ← SQLite setup
├── documents/       ← FAISS vectorstore
├── utils/           ← RAG pipeline
├── ui/              ← Streamlit frontend
├── config.py        ← Configuration
└── main_pipeline.py ← Agent orchestration