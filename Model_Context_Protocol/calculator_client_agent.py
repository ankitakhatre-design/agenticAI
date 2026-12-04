import json
import subprocess
import sys

from agent import MCPAgent


class MCPClient:
    def __init__(self, server_cmd=None):
        if server_cmd is None:
            server_cmd = ["python", "calculator_server.py"]

        self.proc = subprocess.Popen(
            server_cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            bufsize=1,
        )

    def _send(self, msg: dict):
        data = json.dumps(msg)
        print(f"\nSending: {data}", file=sys.stderr)
        self.proc.stdin.write(data + "\n")
        self.proc.stdin.flush()

    def _recv(self):
        line = self.proc.stdout.readline().strip()
        if not line:
            raise RuntimeError("No response received from server.")

        print(f"Received: {line}", file=sys.stderr)
        return json.loads(line)

    def handshake(self):
        init_req = {
            "jsonrpc": "2.0",
            "id": 0,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "TestClient", "version": "0.1"},
            },
        }
        self._send(init_req)
        resp = self._recv()

        initialized_req = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized",
            "params": {},
        }
        self._send(initialized_req)

        return resp

    def list_tools(self):
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        self._send(req)
        return self._recv()

    def get_tools(self):
        response = self.list_tools()
        return response.get("result", {}).get("tools", [])

    def call_tool(self, name: str, **kwargs):
        req = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": name,
                "arguments": kwargs,
            },
        }
        self._send(req)
        return self._recv()

    def call_resource(self, uri: str):
        req = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "resources/read",
            "params": {"uri": uri},
        }
        self._send(req)
        return self._recv()

    def close(self):
        if self.proc:
            self.proc.terminate()
            self.proc.wait()
            self.proc = None


if __name__ == "__main__":
    client = MCPClient()

    try:
        print("\n[MAIN] Performing MCP handshake...")
        handshake_response = client.handshake()

        print("\n[MAIN] Handshake successful:")
        print(handshake_response)

        agent = MCPAgent(client)

        user_request = (
            "Calculate the square root of "
            "the sum of 10 and 20."
        )

        print("\n====================================")
        print(f"USER: {user_request}")
        print("====================================")

        answer = agent.run(user_request)

        print("\n====================================")
        print("FINAL ANSWER:")
        print(answer)
        print("====================================")

    finally:
        client.close()