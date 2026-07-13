import os
import requests
from requests.exceptions import RequestException
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    print("WARNING: OPENROUTER_API_KEY is not set in .env. Using fallback responses.")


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

    if not API_KEY:
        return _fallback_scheme_response(
            "OpenRouter API key is not configured. Returning a local placeholder recommendation.")

    try:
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
            },
            timeout=15
        )

        response.raise_for_status()

        data = response.json()
        return data["choices"][0]["message"]["content"]

    except RequestException as exc:
        print("OpenRouter request failed:", exc)
        return _fallback_scheme_response(
            f"Unable to reach the AI service. Please check your internet connection. Error: {exc}")


def _fallback_scheme_response(reason):
    return (
        f"{reason}\n\n"
        "Fallback recommendation:\n"
        "1. Scheme: Pradhan Mantri Jan Dhan Yojana\n"
        "   - Eligibility: Indian resident with low or no formal bank account.\n"
        "   - Why the user qualifies: Provides financial inclusion support to underserved citizens.\n"
        "   - Benefits: Zero-balance savings account, debit card, insurance cover.\n"
        "   - Application process: Visit any bank branch with Aadhaar and identity proof.\n"
        "   - Required documents: Aadhaar, proof of address, recent photograph.\n\n"
        "2. Scheme: Pradhan Mantri Awas Yojana (Gramin)\n"
        "   - Eligibility: Rural households without pucca houses.\n"
        "   - Why the user qualifies: Aims to provide housing support for low-income rural families.\n"
        "   - Benefits: Subsidized home construction assistance.\n"
        "   - Application process: Apply through your Gram Panchayat or state housing portal.\n"
        "   - Required documents: Aadhaar, income certificate, land ownership documents (if any).\n\n"
        "This is a placeholder result while the AI endpoint is unavailable."
    )
