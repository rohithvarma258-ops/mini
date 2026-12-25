import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="Invoice Email Extractor", page_icon="📄")
st.title("Invoice Email Extractor")

def get_api_key() -> str:
    """Read the API key from Streamlit Secrets or a local .env file."""
    try:
        secret_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        secret_key = ""
    return secret_key or os.getenv("GROQ_API_KEY", "")

api_key = get_api_key()
if not api_key:
    st.error("Groq API key is missing. Add GROQ_API_KEY to Streamlit Secrets or your local .env file.")
    st.stop()

client = Groq(api_key=api_key)
excluded_keywords = ("whisper", "guard", "orpheus", "tts", "compound", "playai")

try:
    available_models = sorted(
        model.id for model in client.models.list().data
        if not any(word in model.id.lower() for word in excluded_keywords)
    )
except Exception as exc:
    st.error(f"Could not load Groq models: {exc}")
    st.stop()

if not available_models:
    st.error("No chat-capable Groq models were returned for this API key.")
    st.stop()

preferred_model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
default_index = available_models.index(preferred_model) if preferred_model in available_models else 0
selected_model = st.selectbox(
    "Select Active Groq Model:",
    available_models,
    index=default_index,
)

email_text = st.text_area("Paste sample invoice email here:", height=200)

log_path = Path(__file__).with_name("log.md")
default_log = "| Name | Company Name | Payment |\n| :--- | :--- | :--- |\n"

if st.button("Extract & Save to Log"):
    if not email_text.strip():
        st.warning("Please paste an email first.")
    else:
        prompt = f"""Extract the Name, Company Name, and Payment/Billing Amount from the email below.
Return ONLY one Markdown table row with exactly three cells:
| Name | Company Name | Payment |
Do not add a header row, explanation, or invented values. If a field is missing, write Not provided.

Email:
{email_text}
"""
        try:
            response = client.chat.completions.create(
                model=selected_model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
            )
            extracted_row = (response.choices[0].message.content or "").strip()
            if not extracted_row.startswith("|") or extracted_row.count("|") < 4:
                raise ValueError("The model response was not a Markdown table row. Try again.")
            needs_header = not log_path.exists() or log_path.stat().st_size == 0
            with log_path.open("a", encoding="utf-8") as log_file:
                if needs_header:
                    log_file.write(default_log)
                log_file.write(extracted_row + "\n")
            st.success("Extracted and saved to log.md.")
            st.code(extracted_row, language="markdown")
        except Exception as exc:
            st.error(f"Extraction failed with {selected_model}: {exc}")

st.subheader("Current log.md Preview")
try:
    log_content = log_path.read_text(encoding="utf-8") if log_path.exists() else default_log
except OSError as exc:
    st.error(f"Could not read log.md: {exc}")
    log_content = default_log

st.markdown(log_content)
st.code(log_content, language="markdown")
