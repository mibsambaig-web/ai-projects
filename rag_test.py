import pypdf
import requests
import chromadb
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# Load PDF
def load_pdf(filename):
    reader = pypdf.PdfReader(filename)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Split into chunks
def split_chunks(text, chunk_size=500):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

# Simple keyword search instead of embeddings
def find_relevant_chunks(chunks, question, n=3):
    question_words = set(question.lower().split())
    scored = []
    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        score = len(question_words & chunk_words)
        scored.append((score, chunk))
    scored.sort(reverse=True)
    return [chunk for _, chunk in scored[:n]]

# Load and split PDF
pdf_text = load_pdf("Mibsam Resume.pdf")
chunks = split_chunks(pdf_text)
print(f"Split into {len(chunks)} chunks")

# Ask a question
question = input("Ask a question: ")
relevant_chunks = find_relevant_chunks(chunks, question)
context = "\n\n".join(relevant_chunks)

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={"Authorization": f"Bearer {api_key}"},
    json={
        "model": "openrouter/free",
        "messages": [
            {"role": "system", "content": f"Answer based on this context:\n\n{context}"},
            {"role": "user", "content": question}
        ]
    }
)

answer = response.json()["choices"][0]["message"]["content"]
print(f"\nAnswer: {answer}")