# Groq model configuration

The Cricket Player Stats Analyst now defaults to `openai/gpt-oss-120b`.

## Configure locally
In `.env`:
```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

The application reads `GROQ_MODEL` from the environment and uses the default above when the variable is not set. You can use `openai/gpt-oss-20b` instead if it is available to your Groq account.

## Configure Streamlit Community Cloud
Add these values in the app's Secrets settings:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
GROQ_MODEL = "openai/gpt-oss-120b"
```

Confirm the model is available to your own API key. Then restart the app and test the question-analysis, player-comparison and match-preview actions.

Never commit API keys or `.env` files.
