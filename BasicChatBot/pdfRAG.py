import os
import cohere
import PyPDF2
import dotenv

# Load environment variables from .env file
dotenv.load_dotenv()

# -----------------------------
# 1. Setup Cohere
# -----------------------------
api_key = os.getenv("COHERE_API_KEY")
co = cohere.Client(api_key)

# -----------------------------
# 2. Read PDF
# -----------------------------
pdf_path = "BasicChatBot\Datapool\info.pdf.pdf"

pdf_text = ""

with open(pdf_path, "rb") as file:
    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pdf_text += text + "\n"

# -----------------------------
# 3. Split into chunks
# -----------------------------
chunk_size = 800
overlap = 100

knowledge_base = []

start = 0

while start < len(pdf_text):
    end = start + chunk_size

    chunk = pdf_text[start:end].strip()

    if chunk:
        knowledge_base.append(chunk)

    start = end - overlap

print(f"Chunks created: {len(knowledge_base)}")


# -----------------------------
# 4. Retrieve documents
# -----------------------------
def retrieve_documents(question, k=5):

    keywords = question.lower().split()

    scored = []

    for chunk in knowledge_base:

        score = sum(
            1 for word in keywords
            if word in chunk.lower()
        )

        if score > 0:
            scored.append((score, chunk))

    scored.sort(reverse=True)

    return [chunk for score, chunk in scored[:k]]


# -----------------------------
# 5. Generate Answer
# -----------------------------
def generate_answer(question, documents):

    context = "\n\n".join(documents)

    prompt = f"""
You are answering questions using ONLY the supplied context.

Context:
{context}

Question:
{question}

If the answer cannot be found in the context, reply exactly:

I couldn't find this information in the document.
"""

    response = co.chat(
        model="command-r-plus-08-2024",
        message=prompt,
        temperature=0.2,
        max_tokens=300
    )

    return response.text.strip()


# -----------------------------
# 6. Ask Question
# -----------------------------
question = "give me some toubleshooting list"

documents = retrieve_documents(question)

answer = generate_answer(question, documents)

print("\nQuestion:")
print(question)

print("\nRetrieved Chunks:")
for i, doc in enumerate(documents, 1):
    print(f"\nChunk {i}")
    print("-" * 60)
    print(doc[:300], "...")

print("\nAnswer:")
print(answer)