import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors

from parser import get_summary, get_top_ips

MODELS = ["gemini-4-hydrogen", "gemini-3.5-flash-lite"]

SYSTEM_INSTRUCTION = """
You are a security assistant that analyzes the SSH log of one server.
The data counts only "Failed password" login events.

Always use the tools to get numbers. Never make up numbers or IPs.
If the question needs data the tools don't provide, say that it can't be determined from this log.

Answer briefly (at most 5 sentences) and mention specific IPs and counts.
If asked what to do, suggest concrete measures.
"""


def ask(question):
    client = genai.Client(http_options=types.HttpOptions(timeout=30_000))
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        tools=[get_summary, get_top_ips],
    )
    for model in MODELS:
        try:
            chat = client.chats.create(model=model, config=config)
            response = chat.send_message(question)
            #for message in chat.get_history():
                #print(message.role, message.parts)
            return response.text
        except Exception as e:
            code = getattr(e, "code", "")
            print(f"{model} failed ({type(e).__name__} {code}), trying the next model...")
        except errors.ServerError:
            print(f"{model} is unavailable, trying the next model...")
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
