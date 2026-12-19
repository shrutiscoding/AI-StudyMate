"""Day 1 test script to verify OpenRouter API connectivity.

Reads OPENROUTER_API_KEY and OPENROUTER_MODEL from the local .env file using
python-dotenv, sends a simple test prompt, and prints the AI response.
Never hard-code or print your actual API key.
"""

import os
import sys

import requests
from dotenv import load_dotenv

OPENROUTER_CHAT_URL = "https://openrouter.ai/api/v1/chat/completions"

PLACEHOLDER_VALUES = {
    "",
    "your_actual_api_key",
    "your_openrouter_api_key",
    "your_selected_model",
}


def is_missing_or_placeholder(value: str | None) -> bool:
    """Return True if an environment variable is unset or still a placeholder."""
    if value is None:
        return True
    return value.strip().lower() in PLACEHOLDER_VALUES


def main() -> int:
    # Load variables from local .env file (never committed to Git).
    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    model = os.getenv("OPENROUTER_MODEL", "").strip()

    if is_missing_or_placeholder(api_key):
        print(
            "Error: OPENROUTER_API_KEY is missing or still set to a placeholder "
            "value.\nPlease add your actual key in the local .env file and run "
            "this script again."
        )
        return 1

    if is_missing_or_placeholder(model):
        print(
            "Error: OPENROUTER_MODEL is missing or still set to a placeholder "
            "value.\nSet a currently available OpenRouter model in .env "
            "(for example: OPENROUTER_MODEL=openrouter/free)."
        )
        return 1

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "X-Title": "AI StudyMate",
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are AI StudyMate, a helpful student learning companion.",
            },
            {
                "role": "user",
                "content": (
                    "Reply in one short sentence confirming that the OpenRouter "
                    "API connection for AI StudyMate is working."
                ),
            },
        ],
        "max_tokens": 120,
    }

    print(f"Sending test request to OpenRouter using model: {model}")

    try:
        response = requests.post(
            OPENROUTER_CHAT_URL,
            headers=headers,
            json=payload,
            timeout=30,
        )
    except requests.exceptions.Timeout:
        print("Error: The request to OpenRouter timed out. Please try again.")
        return 1
    except requests.exceptions.ConnectionError:
        print(
            "Error: Could not connect to OpenRouter. Please check your internet "
            "connection and try again."
        )
        return 1
    except requests.exceptions.RequestException as exc:
        print(f"Error: Network request failed: {exc}")
        return 1

    # Handle HTTP/API error responses without exposing the API key.
    if response.status_code != 200:
        error_detail = f"HTTP {response.status_code}"
        try:
            err_json = response.json()
            message = err_json.get("error", {}).get("message")
            if message:
                error_detail = f"{error_detail} - {message}"
        except ValueError:
            if response.text:
                error_detail = f"{error_detail} - {response.text[:200]}"
        print(f"API Error: {error_detail}")
        return 1

    try:
        data = response.json()
        ai_reply = data["choices"][0]["message"]["content"].strip()
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        print("Error: Received an unexpected response format from OpenRouter.")
        return 1

    if not ai_reply:
        print("Error: OpenRouter returned an empty response.")
        return 1

    used_model = data.get("model", model)
    print("\n--- OpenRouter API Test Successful ---")
    print(f"Model Used: {used_model}")
    print(f"AI Response: {ai_reply}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
