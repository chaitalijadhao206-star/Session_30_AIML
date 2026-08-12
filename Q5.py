from dotenv import load_dotenv
import os
from langchain_mistralai import ChatMistralAI

load_dotenv()

model = ChatMistralAI(
    model="mistral-small-2603",
    api_key=os.getenv("MISTRAL_API_KEY")
)

response = model.invoke(
    "Explain what is Artificial Intelligence in simple words."
)

print(response.content)