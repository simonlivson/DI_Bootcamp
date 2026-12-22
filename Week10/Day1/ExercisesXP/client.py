# client.py - starts server.py as a child process and talks to it over STDIO.
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Tell the client how to start the server: run the command "mcp run server.py"
server_params = StdioServerParameters(command="mcp", args=["run", "server.py"], env=None)


def extract_content(payload):
    """Best-effort to pull text from MCP responses."""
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

            # Ask the server which fixed resources it has
            resources = await session.list_resources()
            print("Resources:", [str(resource.uri) for resource in resources.resources])

            # Ask the server which resource templates it has (greeting://{name} is a template)
            resource_templates = await session.list_resource_templates()
            print("Resource templates:", [template.uriTemplate for template in resource_templates.resourceTemplates])

            # Ask the server which tools it has and print their names
            tools = await session.list_tools()
            print("Tools:", [tool.name for tool in tools.tools])

            # Read the greeting resource for the name "hello"
            greeting = await session.read_resource("greeting://hello")
            print("greeting://hello ->", extract_content(greeting))

            # Call the add tool with a=1 and b=7
            addition = await session.call_tool("add", {"a": 1, "b": 7})
            print("add(a=1, b=7) ->", extract_content(addition))


if __name__ == "__main__":
    # Run the async function above
    asyncio.run(run())
