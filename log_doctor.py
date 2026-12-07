import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from parser import get_summary, get_top_ips
from rag import search_docs

MODELS = ["gemini-4-hydrogen", "gemini-3.5-flash-lite"]

SYSTEM_INSTRUCTION = """
You are a security assistant that analyzes the SSH log of one server.
The data counts only "Failed password" login events.

Always use the tools to get numbers. Never make up numbers or IPs.
If the question needs data the tools don't provide, say that it can't be determined from this log.

If asked what to do, use search_docs and base every recommendation on the notes it returns.
Search separately for each measure you want to recommend, one topic per call.
Only recommend measures described in the returned notes, and include their warnings.
If the notes don't cover the question, say so instead of giving advice from memory.

Answer briefly (at most 6 sentences) and mention specific IPs and counts.
End with one line "Source:" followed by the links of the notes you used.
"""


def ask(question):
    client = genai.Client(http_options=types.HttpOptions(timeout=30_000))
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=[get_summary, get_top_ips, search_docs],
    )
    for model in MODELS:
        try:
            chat = client.chats.create(model=model, config=config)
            response = chat.send_message(question)
            return response.text
        except Exception as e:
            code = getattr(e, "code", "")
            print(f"{model} failed ({type(e).__name__} {code}), trying the next model...")
    return "All models are unavailable right now. Please try again later."


def main():
    load_dotenv()
    if len(sys.argv) < 2:
        print('Usage: python3 log_doctor.py "your question"')
        return
    question = sys.argv[1]
    print(ask(question))


if __name__ == "__main__":
    main()
