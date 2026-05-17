import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {api_key}",
    },
    json={
        "model": "openrouter/free",
        "messages": [
            {"role": "user", "content": "Say hello in one sentence."}
        ]
    }
)

data = response.json()
print(data["choices"][0]["message"]["content"])