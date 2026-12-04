import subprocess #to start and communicate with another Python script
import json #to encode/decode messages as JSON strings.
import sys #used for logging messages to stderr (for debugging).

class MCPClient: #Defines a client that manages communication with the server process.
    def __init__(self, server_cmd=["python", "calculator_server.py"]):
        # Start the MCP server as a subprocess and keeps it running in the background.
        self.proc = subprocess.Popen( #starts the process and connects its input/output streams to pipes.
            server_cmd,#the command to launch the server (a Python script here)
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,#let us send/receive text messages.
            text=True, #makes the pipes handle strings (not bytes).
            bufsize=1 #means line-buffered — good for immediate read/write behavior.
        )

    def _send(self, msg: dict): #sending a request
        data = json.dumps(msg) #Converts a Python dictionary into a JSON string.
        print(f"\n Sending: {data}", file=sys.stderr)  # log request
        self.proc.stdin.write(data + "\n") #Sends the JSON string to the server process via stdin (followed by a newline).
        self.proc.stdin.flush() #Flushes the buffer so the server gets the message immediately.

    def _recv(self): #receiving a response
        line = self.proc.stdout.readline().strip() #Reads one line of output from the server (stdout).
        if not line:
            raise RuntimeError(" No response received from server.") #If nothing is received, raises an error.
        print(f"Received: {line}", file=sys.stderr)  # log response
        return json.loads(line) #Converts it from a JSON string back into a Python dictionary.

    def handshake(self):
        # Step 1: initialize
        #This sends an “initialize” request — typical in RPC protocols.
        #The server is expected to respond with its capabilities or an acknowledgment.
        
        init_req = {
            "jsonrpc": "2.0",
            "id": 0,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "TestClient", "version": "0.1"}
            }
        }
        self._send(init_req)
        resp = self._recv()

        # Step 2: send notifications/initialized (correct name!)
        #This sends a notification back to confirm the initialization sequence.
        #Returns the initial response received from the server.
        
        initialized_req = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized",
            "params": {}
        }
        self._send(initialized_req)
        return resp
    #Asks the server to list all available tools (for example: add, sqrt, divide).
    def list_tools(self):
        req = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        self._send(req)
        return self._recv()
    
    #Sends a command to invoke a tool on the server with given arguments.
    def call_tool(self, name: str, **kwargs):
        req = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": name,
                "arguments": kwargs
            }
        }
        self._send(req)
        return self._recv()
    
    # Calls a resource (like greeting://Hari)
    def call_resource(self, uri: str):
        req = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "resources/read",
            "params": {
                "uri": uri
            }
        }
        self._send(req)
        return self._recv()

if __name__ == "__main__":
    client = MCPClient()

    print("Handshake Response:", client.handshake())
    print("Available Tools:", client.list_tools())
    print("Add Response:", client.call_tool("add", a=10, b=20))
    print("Sqrt Response:", client.call_tool("sqrt", a=16))
    print("Divide Response:", client.call_tool("divide", a=10, b=0))  # test error
    print("Greeting Response:", client.call_resource("greeting://Hari"))