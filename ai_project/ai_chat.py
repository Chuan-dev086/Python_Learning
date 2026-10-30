import os
from openai import OpenAI
from dotenv import load_dotenv

# API key should be stored in a .env file for security reasons
load_dotenv()
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    print("Error: API key is not found. Please check your .env file.")
    exit()

# Initialize the OpenAI client with the API key and base URL
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)


def ask_ai(user_message):
    try:
        response = client.chat.completions.create(
            # Use the Nemotron model for chat completions
            model="nvidia/nemotron-3.5-super-vl:free",
            messages=[{"role": "user", "content": user_message}],
            timeout=30,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Request failed: {e}"


print("🤖 AI Assistant started! Type 'quit' to exit.")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "quit":
        print("Exiting the AI Assistant. Goodbye!")
        break
    print("AI: Thinking...")
    reply = ask_ai(user_input)
    print(f"AI: {reply}")
