import cohere
import pandas as pd
import os
from dotenv import load_dotenv

# 1. Setup Cohere
load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

# 2. Read csv with pandas
csv_path = r"BasicChatBot\Datapool\userstories.csv"

# 3. Extract data into a knowledge base
knowledge_base = []
df = pd.read_csv(csv_path)
if "text" in df.columns:
    knowledge_base = df["text"].tolist()
else:
    # fallback: join all columns per row into a single string
    knowledge_base = (df.astype(str).agg(" | ".join, axis=1)).tolist()

# 4. Define the question
question = "Can I broswe the products using category"

# 5. Prepare the prompt
#    Avoid sending the entire KB if it's large — pick top N items or summarize.
max_context_items = 10
context = " ".join(knowledge_base[:max_context_items])  # choose first 10 docs (or use search)
prompt = f"Context: {context}\n\nQuestion: {question}\nAnswer:"

# 6. Ask Cohere
response = co.chat(
    model='command-r-plus-08-2024',
    message=prompt,
    max_tokens=100,
    temperature=0
)

# 7. Print result
print(f"\nQuestion: {question}")
print(f"Answer: {response.text.strip()}")