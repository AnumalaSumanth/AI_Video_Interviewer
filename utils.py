from dotenv import load_dotenv
import os

import streamlit as st
from pypdf import PdfReader


# Load the local secret file once when the app starts.
load_dotenv()


# Find a required key in the environment or Streamlit secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value.strip()

    # Deployment stores keys in st.secrets instead of a local .env file.
    try:
        value = st.secrets[name]
    except Exception:
        value = ""

    if not value:
        raise Exception(f"A required API key is missing. Open your .env file, add {name}, and restart the app.")
    return str(value).strip()


# Read text safely from an uploaded PDF and keep it within the app limit.
def read_resume(uploaded_file):
    try:
        if not uploaded_file.name.lower().endswith(".pdf"):
            raise Exception("That file is not a PDF. Please upload your resume as a .pdf file.")

        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

        page_text = []
        for page in reader.pages:
            page_text.append(page.extract_text() or "")
        text = "\n\n".join(page_text).strip()
    except Exception as e:
        message = str(e)
        if message.startswith("That file is not a PDF.") or message.startswith("I couldn't open this PDF.") or message.startswith("I couldn't find any text"):
            raise Exception(message)
        raise Exception("I couldn't open this PDF. It may be damaged or password-protected. Please try another file.")

    if len(text) < 100:
        raise Exception("I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text.")
    return text[:6000]


# Remove extra lines and spaces and limit text before it is used in prompts.
def clean_one_line(text, max_length):
    if text is None:
        return ""
    clean = " ".join(str(text).replace("\r", " ").replace("\n", " ").split())
    return clean[:max_length]
