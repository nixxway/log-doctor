import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from parser import get_summary, get_top_ips

MODEL = "gemini-4-hydrogen"

SYSTEM_INSTRUCTION = """
You are a security assistant that analyzes the SSH log of one server.
The data counts only "Failed password" login events.

Always use the tools to get numbers. Never make up numbers or IPs.
If the question needs data the tools don't provide, say that it can't be determined from this log.

Answer briefly (at most 5 sentences) and mention specific IPs and counts.
If asked what to do, suggest concrete measures.
"""


def ask(question):
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            tools=[get_summary, get_top_ips],
        ),
    )
    return response.text


def main():
    load_dotenv()
    if len(sys.argv) < 2:
        print('Usage: python3 log_doctor.py "your question"')
        return
    question = sys.argv[1]
    print(ask(question))


if __name__ == "__main__":
    main()
