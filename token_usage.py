
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError, ServerError

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

try:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents="Explain what an AI Engineer does in simple terms.",
        config=types.GenerateContentConfig(
            temperature=0.7
        )
    )

    print("AI Response:")
    print(response.text)

    usage = response.usage_metadata

    if usage:
        print("\n--- Token Usage ---")
        print("Input tokens:", usage.prompt_token_count)
        print("Output tokens:", usage.candidates_token_count)
        print("Total tokens:", usage.total_token_count)

except ServerError as error:
    print("Temporary server error:", error)

except APIError as error:
    print("Gemini API error:", error)

finally:
    client.close()
