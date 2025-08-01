import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")

def classify_query(query: str) -> bool:
    prompt = f"""
You are a query classifier for a web browser agent. Classify the following query as either "valid" or "invalid":

- A "valid" query is one that asks for information that can be looked up on the web, like facts, places, events, comparisons, how-to guides, or general knowledge.
- An "invalid" query is a command or action-oriented task that requires personal action, such as sending messages, booking tickets, setting reminders, or controlling devices.

Only return one word: "valid" or "invalid".

Query: "{query}"
Answer:
"""
    response = model.generate_content(prompt)
    result = response.text.strip().lower()
    return result == "valid"

