import json
import sys
from jsonschema import ValidationError
#tells Python to change the text encoding used when printing output to standard output (stdout) so that it uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')
from dotenv import load_dotenv
from smolagents import CodeAgent, DuckDuckGoSearchTool
from smolagents import LiteLLMModel
import os
from pydantic import BaseModel, ConfigDict, Field

load_dotenv()

raw_output=""

class Validate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    confirmation_message: str = Field(alias="Confirmation Message", min_length=1)
    order_id: str = Field(alias="id", min_length=1)


# Initialize LLM
model = LiteLLMModel(
    model_id="groq/openai/gpt-oss-120b",
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"]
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

task= """
    1. Go to https://demoblaze.com/
    2. select Nexus 6.
    3. Add Nexus 6 to cart.
    4. Go to cart from menu bar and place order.
    5. populate customer details with realistic data and complete purchase.
    6. Return order ID and the the confirmation message final_answer and add it into the variable raw_output.

"""
agent.run(task)

try:
    start = raw_output.find("{")
    end = raw_output.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError("No JSON structure found in model output")

    json_str = raw_output[start:end]
    parsed = json.loads(json_str)

# ---- Validate using Pydantic ----
    validate_info = Validate.model_validate(**parsed)

    print("\nValidated JSON Output:")  
    print(validate_info.model_dump_json(indent=2, by_alias=True)) 

except (ValueError, json.JSONDecodeError) as e:
    print("\n JSON parse error:", e)
    print("Raw output:", raw_output)
except ValidationError as ve:
    print("\n Validation error:", ve)     

   
