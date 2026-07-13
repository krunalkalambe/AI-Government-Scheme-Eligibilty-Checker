import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

print("OPENROUTER KEY:", API_KEY)

def get_scheme_recommendation(profile):

    prompt = f"""
You are an Indian Government Scheme Advisor.

Analyze this user profile:

{profile}

Provide:

1. Eligible Government Schemes
2. Why the user qualifies
3. Benefits of each scheme
4. Application process
5. Required documents

Format the response professionally.
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
           "model": "meta-llama/llama-3.1-8b-instruct",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    print("Status:", response.status_code)
    print("Response:", response.text)

    if response.status_code != 200:
        return f"OpenRouter Error: {response.text}"

    data = response.json()

    return data["choices"][0]["message"]["content"]