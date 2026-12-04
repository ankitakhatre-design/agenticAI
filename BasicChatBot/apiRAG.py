import requests
import cohere
import os
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

url = "https://dummyjson.com/users"
response = requests.get(url)

data = response.json()
users = data["users"]

print("Total Users:", len(users))

documents = []

for user in users:
    doc = f"""
    Name: {user['firstName']} {user['lastName']}
    Age: {user['age']}
    Email: {user['email']}
    Phone: {user['phone']}
    City: {user['address']['city']}
    Company: {user['company']['name']}
    eyeColor: {user['eyeColor']}
    """
    
    documents.append(doc)

question = "Which user who live in Seattle"

context = " ".join(documents)
prompt = f"Context: {context}\n\nQuestion: {question}\nAnswer:"

# 6. Ask Cohere
response = co.chat(
    model='command-r-plus-08-2024',
    message=prompt,
    max_tokens=250,
    temperature=0.3
)

# 7. Display result
print(f"\nQuestion: {question}")
print(f"Answer: {response.text.strip()}")