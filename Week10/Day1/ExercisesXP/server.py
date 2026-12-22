# server.py - a tiny MCP server called "Demo" that talks over STDIO.
from mcp.server.fastmcp import FastMCP

# Create the MCP server and give it the name "Demo"
mcp = FastMCP("Demo")


# Register "add" as a tool: an action the client can call.
# The parameter names a and b are the ones the exercise asks for.
@mcp.tool()
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    # Add the two numbers and send the sum back to the client
    return a + b


# Register "greet" as a resource template: read-only text that the client reads by URI.
# {name} is a placeholder, so greeting://hello gives name = "hello".
@mcp.resource("greeting://{name}")
def greet(name: str) -> str:
    """Return a greeting for the given name."""
    # Put the name from the URI into the greeting sentence
    return f"Hello, {name}!"


if __name__ == "__main__":
    # Start the server loop; by default it listens on STDIO
    mcp.run()
