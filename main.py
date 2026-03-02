from fastmcp import FastMCP

mcp = FastMCP("Demo Server 🚀")


@mcp.resource("config://version")
def get_version():
    return "1.0.0"


@mcp.resource("user://{user_id}/profile")
def get_profile(user_id: int):
    return {"name": f"User {user_id}", "status": "active"}


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers and return the result"""
    return a + b


@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers"""
    return a * b


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=9000)
