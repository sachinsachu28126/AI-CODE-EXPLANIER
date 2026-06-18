import google.generativeai as genai
import streamlit as st

# ✅ SAFE API KEY LOADING (Streamlit Cloud + Local)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# ✅ USE CORRECT MODEL
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_email(email_type, tone, user_input):

    prompt = f"""
You are a professional corporate email assistant.

Write a formal email.

Email Type: {email_type}
Tone: {tone}
User Input: {user_input}

FORMAT:
Subject:
Greeting:
Body:
Closing:

RULES:
- Professional and human-like
- No extra explanation
- Clean structured output
"""

    try:
        response = model.generate_content(prompt)

        # ✅ SAFE CHECK (prevents crash)
        if response and hasattr(response, "text"):
            return response.text
        else:
            return "Error: No response generated from AI."

    except Exception as e:
        return f"API Error: {str(e)}"