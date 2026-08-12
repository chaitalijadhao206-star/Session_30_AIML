from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.2,
    max_tokens=50,
    api_key=os.getenv("GROQ_API_KEY")
)

response = model.invoke("Introduce yourself in 3 sentences.")

print(response.content)