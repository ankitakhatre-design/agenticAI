import json
from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()


class MCPAgent:

    def __init__(self, calculator_client_agent, model="gpt-6"):

        self.mcp = calculator_client_agent
        self.llm = OpenAI()
        self.model = model

        self.mcp_tools = self.mcp.get_tools()

        self.tools = [
            {
                "type": "function",
                "name": t["name"],
                "description": t.get("description", ""),
                "parameters": t.get("inputSchema", {})
            }
            for t in self.mcp_tools
        ]

    def run(self, request):

        conversation = [
            {"role": "user", "content": request}
        ]

        while True:

            response = self.llm.responses.create(
                model=self.model,
                instructions=(
                    "You are a calculator agent. "
                    "Use MCP tools whenever calculation is required."
                ),
                input=conversation,
                tools=self.tools
            )

            conversation += response.output

            calls = [
                x for x in response.output
                if x.type == "function_call"
            ]

            if not calls:
                return response.output_text

            for call in calls:

                args = json.loads(call.arguments)

                result = self.mcp.call_tool(
                    call.name,
                    **args
                )

                conversation.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(result)
                })