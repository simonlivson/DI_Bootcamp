from mcp.server.fastmcp import FastMCP

# Create the MCP server and give it a name that clients will see after connecting.
mcp = FastMCP("DemoServer")

# Register "add" as a tool: the decorator tells MCP that clients may call this function.
@mcp.tool()
def add(a: int, b: int) -> int:
    "Add two numbers."
    # Return the sum of the two numbers.
    return a + b

# Optional exercise: register "multiply" as a tool as well.
@mcp.tool()
def multiply(a: int, b: int) -> int:
    "Multiply two numbers."
    # Return the product of the two numbers.
    return a * b

# Register "greet" as a tool.
@mcp.tool()
def greet(name: str) -> str:
    "Return a greeting string."
    # Return a greeting message for the given name.
    return f"Hello, {name}! Welcome to the MCP demo server."

# Register a read-only resource (the starter says the server has one resource).
@mcp.resource("config://server-info")
def server_info() -> str:
    "Describe this server."
    return "DemoServer offers the tools add, multiply and greet."

# When the file is started (for example with "mcp run server.py"), serve requests over STDIO.
if __name__ == "__main__":
    mcp.run()
