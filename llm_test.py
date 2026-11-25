from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.5-flash-lite" #"gemini-4-hydrogen"

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model=MODEL,
    contents="In two sentences, what is an SSH brute-force attack?",
)
print(response.text)
