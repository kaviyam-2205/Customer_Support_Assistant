import os
from dotenv import load_dotenv

load_dotenv()

# Groq API
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# SSL Fix for corporate networks
import httpx
HTTP_CLIENT = httpx.Client(verify=False)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATABASE_DIR = os.path.join(BASE_DIR, "database")
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")

# RAG Settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Database
DB_PATH = os.path.join(DATABASE_DIR, "customers.db")