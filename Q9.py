from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_info(topic):
    prompt = f"""
Explain the topic "{topic}" using this format:

Definition:
Give a short and simple definition.

Three Key Points:
1.
2.
3.

Real-Life Example:
Give one simple real-life example.
"""

    response = model.invoke(prompt)
    print(response.content)

generate_info("Machine Learning")