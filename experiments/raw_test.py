import sys

from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.5-flash-lite"


def main():
    load_dotenv()
    log_text = sys.stdin.read()

    prompt = f"""
Here is an SSH server log.

{log_text}

Answer with numbers only:
1. How many "Failed password" lines are there?
2. How many unique IPs appear in those lines?
3. Which 3 IPs have the most "Failed password" lines, and how many each?
"""
    client = genai.Client()
    response = client.models.generate_content(model=MODEL, contents=prompt)
    print(response.text)


if __name__ == "__main__":
    main()
