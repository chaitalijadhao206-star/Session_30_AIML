from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()

prompt = "Write a short creative story about a robot learning to cook."

for temperature in [0.1, 0.7, 1.2]:
    model = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=temperature,
        api_key=os.getenv("GROQ_API_KEY")
    )

    response = model.invoke(prompt)

    print(f"\n===== Temperature: {temperature} =====")
    print(response.content)