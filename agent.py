import asyncio
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

load_dotenv()


async def main():

    client = MultiServerMCPClient(
        {
            "weather": {
                "command": "python",
                "args": ["server.py"],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()

    llm = ChatOpenAI(
        model="gpt-4.1-mini",
        temperature=0
    )

    agent = create_react_agent(
        llm,
        tools
    )

    while True:

        question = input("\nYou : ")

        if question.lower() == "exit":
            break

        response = await agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            }
        )

        print("\nAgent :", response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())