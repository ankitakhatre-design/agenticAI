import sys
sys.stdout.reconfigure(encoding='utf-8')
from smolagents import LiteLLMModel, OpenAIModel
from smolagents import CodeAgent, DuckDuckGoSearchTool
from dotenv import load_dotenv
import os

load_dotenv()

model = OpenAIModel(
    model_id="gpt-5-nano-2025-08-07",
    api_key=os.getenv("OPENAI_API_KEY")
)
raw_output =""
model = LiteLLMModel(
    model_id="groq/openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
)

agent = CodeAgent(
    tools=[DuckDuckGoSearchTool()],
    model=model,
    additional_authorized_imports=[
        "selenium",
        "selenium.webdriver",
        "selenium.webdriver.common.by",
        "selenium.webdriver.common.keys",
        "selenium.webdriver.support.ui",
        "selenium.webdriver.support.expected_conditions",
        "webdriver_manager",
        "selenium.webdriver.chrome.service",
        "webdriver_manager.chrome"
    ],
    max_steps=6,  # prevents infinite loops
    verbosity_level=2,
    #use_cache=True
)
task= """
 1. Go to https://dummyjson.com/docs
2. Click on Recipe
3. Click on Add Recipe
4. Add the recipe with following details:
    1. . Add Recipe for 
    2. Name:Shakshouka
    3. Ingredients:
        1. Eggs
        2. Tomatoes, 
        3. olive oil, 
        4. peppers, 
        5. Onion,
        6. garlic,
        7. cumin, 
        8. paprika,
        9. cayenne pepper
        10. tomato puree
        11. Cheese
    4. Instructions:
        1. In a pan, add oil, garlic, onion, peppers and saute it well.
        2. Add tomato puree and mix it well. Add little water and cook for five minutes.
        3. Now, with the help of a wooden spoon make a well in the sauce.
        4. Add grated cheese into each well and crack the egg into each well.
        5. Cover the pan and cook for 5-8 minutes, or until the eggs are done.
        6. Drizzle some olive oil on top.
        7. Garnish it with cayenne pepper. Serve hot.
    5. prepTimeMinutes:10,
    6. cookTimeMinutes:20,
    7. servings:4,
    8. difficulty:"Easy",
    9. "cuisine":"International",
    10. "caloriesPerServing":300,
5. Get the recipe Id. Print
6. Update the added recipe(Shakshouka) for its cuisine to Maghrebi
7. Delete recipe Aloo Keema and validate 
    1.   "isDeleted": true
"""

agent.run(task)  # str
