import sys
import math
#from mcp.server.fastmcp import FastMCP
from mcp.server.mcpserver import MCPServer

# Force logs to stderr (to avoid polluting JSON over stdout)
print = lambda *a, **k: __builtins__.print(*a, **{**k, "file": sys.stderr})

#mcp = FastMCP("Calculator")
mcp =  MCPServer("Calculator")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# subtraction tool
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return int(a - b)

@mcp.tool()
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b

# multiplication tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return int(a * b)

@mcp.tool()
def sqrt(a: int) -> float:
    """Square root of a number"""
    if a < 0:
        raise ValueError("Cannot take sqrt of a negative number")
    return math.sqrt(a)

# cube root tool
@mcp.tool()
def cbrt(a: int) -> float:
    """Cube root of a number"""
    return float(a ** (1/3))

# factorial tool
@mcp.tool()
def factorial(a: int) -> int:
    """factorial of a number"""
    return int(math.factorial(a))

# log tool
@mcp.tool()
def log(a: int) -> float:
    """log of a number"""
    return float(math.log(a))

# modulo tool
@mcp.tool()
def remainder(a: int, b: int) -> int:
    """remainder of two numbers divison"""
    return int(a % b)

# power tool
@mcp.tool()
def power(a: int, b: int) -> int:
    """Power of two numbers"""
    return int(a ** b)

@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Personalized greeting"""
    return f"Hello, {name}!"

if __name__ == "__main__":
    # IMPORTANT: stdio only
    mcp.run(transport="stdio")
