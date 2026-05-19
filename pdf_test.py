import pypdf
import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# Load the PDF
def load_pdf(filename):
    reader = pypdf.PdfReader(filename)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Ask a question about the PDF
def ask(pdf_text, question):
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "openrouter/free",
            "messages": [
                {"role": "system", "content": f"Answer questions based on this document:\n\n{pdf_text[:4000]}"},
                {"role": "user", "content": question}
            ]
        }
    )
    return response.json()["choices"][0]["message"]["content"]

pdf_text = load_pdf("Mibsam Resume.pdf")
print(f"Loaded PDF with {len(pdf_text)} characters")

question = input("Ask a question about the PDF: ")
answer = ask(pdf_text, question)
print(f"\nAnswer: {answer}")