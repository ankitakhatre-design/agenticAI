import openpyxl
import cohere
import os
from dotenv import load_dotenv

# 1. Setup Cohere
load_dotenv()
api_key = os.getenv("COHERE_API_KEY")
if not api_key:
    raise ValueError("COHERE_API_KEY not found.")

co = cohere.ClientV2(api_key=api_key)

# 2. Read Excel with openpyxl
wb = openpyxl.load_workbook("BasicChatBot\Datapool\saucedemo_usercredentials.xlsx")
ws = wb.active

# 3. Extract data into a knowledge base
knowledge_base = []
for row in ws.iter_rows(min_row=2, values_only=True):  # Skip header row
    username, password = row
    if username and password:
        knowledge_base.append({
            "text": f"Username: {username}, Password: {password}"
        })

# 4. Define the question
question = "What is the password for Username :problem_user?"

# 5. Prepare the prompt
context = " ".join([doc["text"] for doc in knowledge_base])
prompt = f"Context: {context}\n\nQuestion: {question}\nAnswer:"

# 6. Ask Cohere
response = co.chat(
        model="command-a-03-2025",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=200
    )
answer=""
for item in response.message.content:
        if hasattr(item, "text"):
            answer += item.text

# 7. Print result
print(f"\nQuestion: {question}")
print(f"Answer: {answer.strip()}")