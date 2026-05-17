import requests
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

conversation = []

def chat(user_message):
    conversation.append({"role": "user", "content": user_message})

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
        },
        json={
            "model": "openrouter/free",
            "messages": conversation
        }
    )

    data = response.json()
    reply = data["choices"][0]["message"]["content"]
    conversation.append({"role": "assistant", "content": reply})
    return reply

print("Chatbot ready! Type 'quit' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    response = chat(user_input)
    print(f"Bot: {response}\n")