import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")

def summarize_content(query: str, text: str) -> str:
    prompt = f"""
Summarize this content in a structured format:
"{query}"

Content:
{text[:15000]}
"""
    response = model.generate_content(prompt)
    return response.text.strip()
