import sys
import json
from typing import List
from pydantic import BaseModel, ValidationError
import cohere
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv()

# ---- Define Output Schema ----
class GitanjaliInfo(BaseModel):
    writer: str
    prize_received: bool
    year:int
    best_selling_book:list[str]

# ---- Initialize Cohere ----
co = cohere.ClientV2()

prompt = """
You are a reasoning AI.
1. Who is the writer of the book "Gitanjali"?
2. Did the writer recieve any Nobel prize for that?
3. Which year was it?
4. Name few best selling books by this writer.
{
    "writer": "...",
    "prize_received": true,
    "year":...,
    "best_selling_book":list[str]
}
"""
# ---- Call Cohere V2 Chat API ----
response = co.chat(
    model="command-a-reasoning-08-2025",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt}
            ]
        }
    ],
)

raw_output = ""

# ---- Collect all possible text outputs ----
if hasattr(response, "message") and hasattr(response.message, "content"):
    for item in response.message.content:
        if hasattr(item, "text") and item.text:
            raw_output += item.text.strip()
        elif hasattr(item, "response_text") and item.response_text:
            raw_output += item.response_text.strip()
        elif hasattr(item, "content") and isinstance(item.content, str):
            raw_output += item.content.strip()
else:
    print("No valid content found in response object!")

print("\n Raw model output:\n", raw_output)

# ---- Extract JSON safely ----
try:
    start = raw_output.find("{")
    end = raw_output.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError("No JSON structure found in model output")

    json_str = raw_output[start:end]
    parsed = json.loads(json_str)

    # ---- Validate using Pydantic ----
    gitanjali_info = GitanjaliInfo(**parsed)
    print("\n Validated JSON Output:")
    print(gitanjali_info.model_dump_json(indent=2, ensure_ascii=False)) 

except (ValueError, json.JSONDecodeError) as e:
    print("\n JSON parse error:", e)
    print("Raw output:", raw_output)
except ValidationError as ve:
    print("\n Validation error:", ve)    