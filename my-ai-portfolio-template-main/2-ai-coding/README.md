# AI Coding – Invoice Email Extractor

## Project
The Invoice Email Extractor is a Streamlit application that uses the Groq API to extract a person's name, company name and payment/billing amount from pasted invoice email text. It appends the extracted row to `log.md`.

## AI coding task
"Review this Streamlit invoice extractor. Improve API-key handling, model selection, and error handling without changing its purpose."

## Bug found in the original code
The original code read the key directly with `st.secrets["GROQ_API_KEY"]`. When running locally without a configured Streamlit Secrets file, the app could stop before showing its interface. It also did not handle a failed model-list request or an empty model list clearly.

## Fix applied
1. Added `load_dotenv()` and a `get_api_key()` function. The app checks Streamlit Secrets first, then the local `.env` file.
2. Added clear handling if the API key is missing.
3. Added error handling for model-list retrieval and an empty model list.
4. Added `GROQ_MODEL` as a preferred model setting, defaulting to `openai/gpt-oss-120b` when available in the account's returned model list.
5. Added response validation before appending the extracted row.
6. Used a path next to the Python file for `log.md`, so the log is not dependent on the terminal's current working directory.

## Important code excerpt
```python
def get_api_key() -> str:
    try:
        secret_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        secret_key = ""
    return secret_key or os.getenv("GROQ_API_KEY", "")
```

## How to test
1. Install dependencies from `requirements.txt`.
2. Add `GROQ_API_KEY` to Streamlit Secrets or a local `.env` file.
3. Run `streamlit run file_extract.py`.
4. Paste a sample invoice email and click **Extract & Save to Log**.
5. Confirm the output contains the three requested fields and a new row is appended to `log.md`.
6. Test without an API key and confirm that a clear error is shown instead of an unhandled traceback.

## Test status
The code has been updated and syntax-checked. A live Groq API test still requires your own API key and should be marked PASS only after you run it.

## Learning
AI can help improve existing code, but generated changes must be reviewed and tested. Handling missing configuration and API failures makes the application easier to run and debug.
