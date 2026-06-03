from groq import Groq
from dotenv import load_dotenv
import os
import httpx

load_dotenv()

# SSL fix for corporate network
http_client = httpx.Client(verify=False)

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=http_client
)

print("Testing Groq API connection...")
print(f"Using model: llama-3.3-70b-versatile")
print("-" * 40)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": "Say hello and introduce yourself in 2 lines."}
    ]
)

print(response.choices[0].message.content)
print("-" * 40)
print("✅ Groq API is working!")