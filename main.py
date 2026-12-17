
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError, ServerError

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

MODEL_NAME = "gemini-3.5-flash-lite"

client = genai.Client(api_key=API_KEY)

system_instruction = """
You are a helpful AI assistant.

Rules:
- Give clear and accurate answers.
- Explain technical concepts simply.
- Use examples when useful.
- If you are unsure, say so.
"""

chat = client.chats.create(
    model=MODEL_NAME,
    config=types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=0.7
    )
)

def generate_response(user_message):

    response_stream = chat.send_message_stream(
        message=user_message
    )

    print("\nAI: ", end="", flush=True)

    for chunk in response_stream:
        if chunk.text:
            print(chunk.text, end="", flush=True)

    print("\n")

def start_chatbot():

    print("\n===== Gemini AI Chatbot =====")
    print("Ask me anything!")
    print("Type 'exit' to close the chatbot.\n")

    while True:

        user_message = input("You: ").strip()

        if not user_message:
            print("Please enter a message.\n")
            continue

        if user_message.lower() in ["exit", "quit"]:
            print("\nGoodbye! Chatbot closed.")
            break

        try:
            generate_response(user_message)

        except ServerError as error:
            print(f"\nTemporary server error: {error}")
            print("Please try again later.\n")

        except APIError as error:
            print(f"\nGemini API error: {error}\n")

        except Exception as error:
            print(f"\nUnexpected error: {error}\n")


try:
    start_chatbot()

except KeyboardInterrupt:
    print("\nChatbot stopped by user.")

finally:
    client.close()
