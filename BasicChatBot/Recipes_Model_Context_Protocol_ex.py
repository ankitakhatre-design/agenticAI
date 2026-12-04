import os
import sys
#from mcp.server.fastmcp import FastMCP
import cohere
from dotenv import load_dotenv
from mcp.server.mcpserver import MCPServer
import requests

# Force logs to stderr (to avoid polluting JSON over stdout)
print = lambda *a, **k: __builtins__.print(*a, **{**k, "file": sys.stderr})

#mcp = FastMCP("Calculator")
mcp =  MCPServer("Reciepe Finder")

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
    Rating: {recipe['rating']}
    Calories per Serving: {recipe['caloriesPerServing']}
    """

    documents.append(doc)


@mcp.tool()
def find_recipe_by_name(recipe_name: str) -> list[str]:
    matches = []

    for doc in documents:
        if recipe_name.casefold() in doc.casefold():
            matches.append(doc)

    return matches

# subtraction tool
@mcp.tool()
def find_recipes_rated_above_4_5() -> list[str]:
    matches = []

    for doc in documents:
        for line in doc.splitlines():
            if line.strip().startswith("Rating:"):
                rating = float(line.split(":", 1)[1].strip())
                if rating > 4.5:
                    matches.append(doc)  # Keep the full recipe
                
    return matches
    

@mcp.tool()
def find_recipe_by_cuisine(cuisine) ->  list[str]:
    """Find a recipe by its cuisine"""
    matches = []
    for doc in documents:
        if f"Cuisine: {cuisine}" in doc:
            matches.append(doc)
    return matches


if __name__ == "__main__":
    # IMPORTANT: stdio only
    mcp.run(transport="stdio")
