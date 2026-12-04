import sys
sys.stdout.reconfigure(encoding='utf-8')
from smolagents import LiteLLMModel, OpenAIModel
from smolagents import CodeAgent, DuckDuckGoSearchTool
from dotenv import load_dotenv
import os

load_dotenv()

#model = OpenAIModel(
#    model_id="gpt-5-nano-2025-08-07",
##    api_key=os.getenv("OPENAI_API_KEY")
#)

model = LiteLLMModel(
    model_id="openrouter/openai/gpt-4.1-mini",
    api_key=os.environ["OPENROUTER_API_KEY"],
    max_tokens=1500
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
    1. Go to https://demoblaze.com/
    2. select Nexus 6.
    3. Add Nexus 6 to cart.
    4. Go to cart from menu bar and place order.
    5. populate customer details with realistic data and complete purchase.
    6. Return order ID and the the confirmation message.
"""
agent.run(task)