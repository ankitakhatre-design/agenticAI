import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By
import cohere
import faiss
import numpy as np
import json
import sys
import os
from dotenv import load_dotenv

load_dotenv()


# Attempt to ensure UTF-8 output on Windows consoles
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    #older Pythons or environments may not support reconfigure; ignore
    pass

driver = webdriver.Chrome()

driver.get(
    "https://www.imdb.com/title/tt33764258"
)
time.sleep(20)
page_content=driver.find_element(By.TAG_NAME, "body").text

driver.quit()

chunk_size = 500

chunks = [
    page_content[i:i + chunk_size]
    for i in range(0, len(page_content), chunk_size)
]

print(f"Total Chunks: {len(chunks)}")

# -----------------------------
# STEP 3: Generate embeddings
# -----------------------------

api_key = os.getenv("COHERE_API_KEY")

if not api_key:
    raise ValueError("COHERE_API_KEY not found.")

co = cohere.Client(api_key)

review_response = co.chat(
    message=f"""
    Extract all featured reviews from the page content.

    Page Content:
    {page_content}

    Return ONLY valid JSON in this format:

    [
      {{
        "username":"user1",
        "review":"decent movie with good acting"
      }}
    ]
    """
)

reviews_json = review_response.text.strip()

# Remove markdown if present
reviews_json = reviews_json.replace("```json", "").replace("```", "")

reviews = json.loads(reviews_json)

print(f"Extracted {len(reviews)} reviews")

# ----------------------------
# STEP 3: CREATE DOCUMENTS
# ----------------------------

documents = []

for item in reviews:
    documents.append(
        f"User: {item['username']}\nReview: {item['review']}"
    )

# ----------------------------
# STEP 4: EMBEDDINGS
# ----------------------------

embedding_response = co.embed(
    texts=documents,
    model="embed-english-v3.0",
    input_type="search_document"
)

embeddings = np.array(
    embedding_response.embeddings,
    dtype=np.float32
)

# ----------------------------
# STEP 5: STORE IN FAISS
# ----------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("FAISS index created")

# ----------------------------
# STEP 6: USER QUERY
# ----------------------------

user_query = "Provide a summary of all user reviews"

# Query embedding

query_embedding = co.embed(
    texts=[user_query],
    model="embed-english-v3.0",
    input_type="search_query"
)

query_vector = np.array(
    query_embedding.embeddings,
    dtype=np.float32
)

# Retrieve top reviews

k = min(10, len(documents))

distances, indices = index.search(query_vector, k)

retrieved_reviews = []

for idx in indices[0]:
    retrieved_reviews.append(documents[idx])

context = "\n\n".join(retrieved_reviews)

print("\nRetrieved Context:\n")
print(context)

# ----------------------------
# STEP 7: GENERATE ANSWER
# ----------------------------

rag_response = co.chat(
    message=f"""
    Use ONLY the reviews below.

    Reviews:
    {context}

    Question:
    {user_query}

    Generate:
    - Overall sentiment
    - Positive themes
    - Negative themes
    - Final summary
    """
)

print("\n===== RAG ANSWER =====\n")
print(rag_response.text)