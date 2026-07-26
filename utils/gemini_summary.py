import requests
import os

from dotenv import load_dotenv

# Load .env from the project root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))
API_KEY = os.getenv("OPENROUTER_API_KEY")
print(" gemini API_KEY:", API_KEY)


def generate_summary(df, quality, score):

    prompt = f"""
You are a Senior Data Analyst.

Analyze this dataset.

Dataset Statistics

Rows: {quality["rows"]}
Columns: {quality["columns"]}
Missing Values: {quality["missing"]}
Duplicate Rows: {quality["duplicates"]}
Numeric Columns: {quality["numeric"]}
Quality Score: {score}%

Generate the report using Markdown only.

Do NOT use HTML.
Do NOT use CSS.
Do NOT use <div>, <p>, <h2>, <br> or any HTML tags.

Use exactly this format:

## Executive Summary
(2–3 lines)

## Key Findings
- Point 1
- Point 2
- Point 3

## Recommendations
- Point 1
- Point 2
- Point 3

Keep the report professional, concise and suitable for a business report.
Do NOT include internal reasoning or thinking process.
Return only the final report.
"""

    response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "model": "openai/gpt-oss-20b:free",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "reasoning": {
            "effort": "low"
        }
    }

)

    print(response.status_code)
    print(response.text)

    response.raise_for_status()

    result = response.json()["choices"][0]["message"]["content"]

    # Remove reasoning if present
    if "<think>" in result:
        result = result.split("</think>")[-1].strip()

    return result