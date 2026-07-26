import os
import requests
from dotenv import load_dotenv

# Load .env from the project root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

API_KEY = os.getenv("OPENROUTER_API_KEY")

print("DATASET CHAT API:", API_KEY)


def ask_dataset(df, question ):

    preview = df.head(15).to_string()

    prompt = f"""
You are a professional Data Analyst.

Dataset Preview

{preview}

User Question

{question}

Answer clearly and professionally.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-oss-20b:free",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload
    )

    data = response.json()

    print(data)

    if "choices" in data:
        return data["choices"][0]["message"]["content"]
    else:
        return f"API Error:\n{data}"