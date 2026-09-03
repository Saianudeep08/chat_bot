# AI Chatbot

A lightweight Python chatbot project demonstrating integration with Google's Gemini generative AI SDK.

## Tech Stack

- Python
- Google GenAI SDK
- Gemini API

## Run Locally

1. Install the dependency:

```bash
pip install -U google-genai
```

2. Configure your API key as an environment variable. Do **not** commit API keys to GitHub.

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="your-api-key"
```

**Windows Command Prompt:**

```cmd
set GEMINI_API_KEY=your-api-key
```

3. Start the application:

```bash
python app.py
```

## Security Note

API credentials should always be supplied through environment variables or a secure secret manager. Never place real API keys directly in source code or documentation.

## Project Scope

This is a learning-focused AI integration project demonstrating how a Python application can connect to a generative AI API.
