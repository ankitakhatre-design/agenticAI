import sys
#tells Python to change the text encoding used when printing output to standard output (stdout) so that it uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')
from dotenv import load_dotenv
from smolagents import CodeAgent, DuckDuckGoSearchTool
from smolagents import LiteLLMModel
import os

load_dotenv()

model = LiteLLMModel(
    model_id="openrouter/meta-llama/llama-3.3-70b-instruct",
    api_key=os.environ["OPENROUTER_API_KEY"]
)
            
# Create the agent
agent = CodeAgent(
    tools=[DuckDuckGoSearchTool()],
    model=model,
    additional_authorized_imports=[
        "requests",                    #allow HTTP calls
        "json",
        "selenium",
        "selenium.webdriver",
        "selenium.webdriver.common.by",
        "selenium.webdriver.common.keys",
        "selenium.webdriver.support.ui",
        "selenium.webdriver.support.expected_conditions",
        "webdriver_manager",
        "webdriver_manager.chrome",
        "selenium.webdriver.chrome.service"
    ]
)

# Define the task
task = """
You are a Python automation expert. Write and RUN a complete Selenium script now (no placeholders)
to automate adding,retreiving and updating a product on https://api.restful-api.dev/objects with these steps:

1) Send a POST request with product details:
{
   "name": "Apple MacBook Pro 16",
   "data": {
      "year": 2026,
      "price": 5849.99,
      "CPU model": "Intel Core i9",
      "Hard disk size": "1 TB"
   }
}
2) Assert server response code 200/201, extract and print response body containing id and createdAt
3) Send a GET request to fetch details of newly created object.
4) Send a PATCH request to update product name:
{
   "name": "Apple MacBook Pro Gold"
}
5) Assert and print server response body contains property updatedAt.

Constraints & quality:
- Use explicit waits (WebDriverWait) instead of sleeps except where unavoidable.
- Wrap the whole flow in a main() with try/finally to always quit the driver.
- Print concise progress logs so the user can follow along.
- If any step fails, raise a clear Exception with context.

Run the code after writing it so we see console output immediately.
Do NOT use input() or require any manual steps. Execute end-to-end.
"""
agent.run(task)