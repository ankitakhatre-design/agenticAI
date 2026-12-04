import requests
import cohere
import os
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

url = "https://dummyjson.com/recipes"
response = requests.get(url)

data = response.json()
recipes = data["recipes"]

print("Total Recipes:", len(recipes))

documents = []

for recipe in recipes:
    doc = f"""
    Name: {recipe['name']}
    Ingredients: {', '.join(recipe['ingredients'])}
    Instructions: {recipe['instructions']}
    Prep Time: {recipe['prepTimeMinutes']} minutes
    Cook Time: {recipe['cookTimeMinutes']} minutes
    Servings: {recipe['servings']}
    Difficulty: {recipe['difficulty']}
    Cuisine: {recipe['cuisine']}
    Calories per Serving: {recipe['caloriesPerServing']}
    """

    documents.append(doc)

question = """which recipes I can try with these ingredients(RAG)?

Parmesan cheese
Chicken
Veggies-bell peppers, cucumber
Avocado and some mangoes"""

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