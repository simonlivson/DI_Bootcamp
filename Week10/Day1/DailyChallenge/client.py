# client.py - starts server.py with this same Python interpreter and talks to it over STDIO.
import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Use local server.py with this interpreter to avoid PATH conflicts
SERVER_PATH = Path(__file__).parent / "server.py"
server_params = StdioServerParameters(
    command=sys.executable, args=[str(SERVER_PATH)], env=None
)


def extract_content(payload):
    # A read_resource answer keeps its text in payload.contents[0].text
    if hasattr(payload, "contents"):
        contents = payload.contents
        if contents:
            first = contents[0]
            if hasattr(first, "text"):
                return first.text
            if isinstance(first, dict) and "text" in first:
                return first["text"]
            return str(first)
    # A call_tool answer keeps its text in payload.content[0].text
    if hasattr(payload, "content"):
        tool_content = payload.content
        if isinstance(tool_content, list) and tool_content and hasattr(tool_content[0], "text"):
            return tool_content[0].text
        return tool_content
    return str(payload)


async def run():
    # Start the server process and open the STDIO connection to it
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Do the MCP handshake before sending any other request
            await session.initialize()

            # Ask the server which resources it has and print each URI and name
            resources = await session.list_resources()
            print("Resources:")
            for resource in resources.resources:
                print(f"- {resource.uri} ({resource.name or ''})")

            # Ask the server which tools it has and print each tool name
            tools = await session.list_tools()
            print("Tools:")
            for tool in tools.tools:
                print(f"- {tool.name}")

            # Read the list of supported cities
            cities = await session.read_resource("cities://list")
            print("cities://list ->")
            print(extract_content(cities))

            # Ask for the weather in Paris
            paris_weather = await session.call_tool("get_weather", {"city": "Paris"})
            print("get_weather(Paris) ->", extract_content(paris_weather))

            # Ask for a city that is not supported, to see the error message
            berlin_weather = await session.call_tool("get_weather", {"city": "Berlin"})
            print("get_weather(Berlin) ->", extract_content(berlin_weather))


if __name__ == "__main__":
    # Run the async function above
    asyncio.run(run())
