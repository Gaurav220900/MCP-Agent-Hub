import asyncio

from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            # Initialize the connection
            await session.initialize()

            print("\nConnected to MCP Server\n")

            # List available tools
            tools = await session.list_tools()

            print("Available Tools:\n")

            for tool in tools.tools:
                print(f"- {tool.name}")
                print(f"  Description: {tool.description}")
                print()
            
            print("\nCalling weather tool...\n")

            result = await session.call_tool(
                "weather",
                {
                    "city": "Delhi"
                }
            )

            print(result)


if __name__ == "__main__":
    asyncio.run(main())