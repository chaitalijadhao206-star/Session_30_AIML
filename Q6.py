from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

load_dotenv()

groq = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY")
)

mistral = ChatMistralAI(
    model="mistral-small-2603",
    api_key=os.getenv("MISTRAL_API_KEY")
)

question = "What are the advantages of using LangChain?"

groq_response = groq.invoke(question)
mistral_response = mistral.invoke(question)

print("===== Groq Response =====")
print(groq_response.content)

print("\n===== Mistral Response =====")
print(mistral_response.content)