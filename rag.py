import json
import math
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

DOCS_DIR = Path("docs")
INDEX_FILE = Path("index.json")
EMBED_MODEL = "gemini-embedding-001"
TOP_K = 3


def cosine(a, b):
    scalar_product = sum(x * y for x, y in zip(a, b))
    len_a = math.sqrt(sum(x ** 2 for x in a))
    len_b = math.sqrt(sum(x ** 2 for x in b))
    return scalar_product/(len_a * len_b)


def load_notes():
    notes = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        source_line, text = path.read_text().split("\n", 1)
        notes.append({
            "file": path.name,
            "source": source_line.removeprefix("Source: "),
            "text": text.strip(),
        })
    return notes


def embed(texts, task_type):
    client = genai.Client()
    result = client.models.embed_content(
        model=EMBED_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(task_type=task_type),
    )
    return [e.values for e in result.embeddings]


def build_index():
    notes = load_notes()
    vectors = embed([note["text"] for note in notes], "RETRIEVAL_DOCUMENT")
    for note, vector in zip(notes, vectors):
        note["vector"] = vector
    INDEX_FILE.write_text(json.dumps(notes))
    return notes


def load_index():
    if INDEX_FILE.exists():
        return json.loads(INDEX_FILE.read_text())
    return build_index()


def search_docs(query: str) -> list:
    """Search short notes from the official OpenSSH and fail2ban documentation.
    Use it for advice on securing the SSH server. Returns the 3 most relevant notes, each with its source link and text."""
    index = load_index()
    query_vector = embed([query], "RETRIEVAL_QUERY")[0]
    scored = [(cosine(query_vector, note["vector"]), note) for note in index]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [{"source": note["source"], "text": note["text"]} for score, note in scored[:TOP_K]]


if __name__ == "__main__":
    load_dotenv()
    for note in search_docs("How do I stop brute-force attacks on SSH?"):
        print(note["source"])
