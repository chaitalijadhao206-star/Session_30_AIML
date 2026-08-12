from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")

if not groq_key or not mistral_key:
    print("Error: API key is missing.")
    exit()

def main():
    print("===== Multi-Model Assistant =====")
    print("1. Groq")
    print("2. Mistral")

    choice = input("Choose model (1 or 2): ")

    question = input("Enter your question: ")

    try:
        if choice == "1":
            model = ChatGroq(
                model="llama-3.1-8b-instant",
                api_key=groq_key
            )
            response = model.invoke(question)
            print("\nGroq Response:")
            print(response.content)

        elif choice == "2":
            model = ChatMistralAI(
                model="mistral-small-2603",
                api_key=mistral_key
            )
            response = model.invoke(question)
            print("\nMistral Response:")
            print(response.content)

        else:
            print("Invalid choice.")

    except Exception as e:
        print("Model error:", e)


while True:
    main()

    again = input("\nType 'quit' to exit or press Enter to continue: ")

    if again.lower() == "quit":
        print("Assistant stopped.")
        break