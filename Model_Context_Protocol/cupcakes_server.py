import sys

#from mcp.server.fastmcp import FastMCP
from mcp.server.mcpserver import MCPServer

# Force logs to stderr (to avoid polluting JSON over stdout)
print = lambda *a, **k: __builtins__.print(*a, **{**k, "file": sys.stderr})

#mcp = FastMCP("Calculator")
mcp =  MCPServer("CupCake") 

RECORDS = [
    {"id": "1", "type": "Red Velvet", "status": "processing", "customer": "Krish"},
    {"id": "2", "type": "Blueberry Cheese", "status": "completed", "customer": "Meera"},
    {"id": "3", "type": "Irish Hazelnut", "status": "processing", "customer": "Jack"},
    {"id": "4", "type": "Butter Scotch", "status": "pending", "customer": "Noel"},
    {"id": "5", "type": "Vanilla", "status": "completed", "customer": "Kalki"}
]

@mcp.resource("records://{customer}")
def get_customer_order(customer: str) -> str:
    """Get personalized order details by customer name"""

    for record in RECORDS:
        if record["customer"].lower() == customer.lower():
            return (
                f"Hello {record['customer']}!! "
                f"Your order id {record['id']} "
                f"for {record['type']} "
                f"is {record['status']}."
            )

    return f"Sorry, no order found for {customer}."

@mcp.tool()
def Order_by_Id(id: str) -> dict:
    """Get order details by order ID"""

    for record in RECORDS:
        if record["id"] == id:
            return record

    return {"error": f"Order with ID {id} not found"}

@mcp.tool()
def Order_by_Type(type: str) -> dict:
    
    for record in RECORDS:
        if record["type"] == type:
            return record

    return {"error": f"Order with Type {type} not found"}

@mcp.tool()
def Order_by_Status(status: str) -> dict:
    
    for record in RECORDS:
        if record["status"] == status:
            return record

    return {"error": f"Order with Status {status} not found"}
    

if __name__ == "__main__":
    # IMPORTANT: stdio only
    mcp.run(transport="stdio")
