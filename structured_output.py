
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

response_schema = {
    "type": "OBJECT",
    "properties": {
        "name": {
            "type": "STRING"
        },
        "age": {
            "type": "INTEGER"
        },
        "skills": {
            "type": "ARRAY",
            "items": {
                "type": "STRING"
            }
        }
    },
    "required": ["name", "age", "skills"]
}

try:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=(
            "Extract the details from this text: "
            "John is 25 years old and knows Python and FastAPI."
        ),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_schema
        )
    )

    result = json.loads(response.text)

    print("Structured Output:")
    print(json.dumps(result, indent=4))

    print("\nName:", result["name"])
    print("Age:", result["age"])
    print("Skills:", result["skills"])

finally:
    client.close()
