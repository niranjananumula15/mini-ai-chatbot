# Gemini AI Chatbot

A conversational AI chatbot built with Python and Google's Gemini API using the Google GenAI SDK.

## Features

- Gemini API integration
- Environment-based API key management
- System instructions
- Multi-turn conversation history
- Streaming responses
- Structured JSON outputs
- API error handling
- Token usage monitoring
- Graceful chatbot shutdown

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv
- JSON

## Project Structure

```text
llm-api-practice/
├── main.py
├── structured_output.py
├── token_usage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
```

5. Run the chatbot:

```bash
python main.py
```

## Learning Outcomes

This project demonstrates practical implementation of LLM APIs, conversational AI, streaming, structured outputs, error handling, and token usage monitoring.