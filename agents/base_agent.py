import asyncio
from abc import ABC

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()


class BaseAgent(ABC):

    def __init__(
        self,
        server_name: str,
        module_name: str,
        model: str = "gpt-4.1-mini",
    ):

        self.server_name = server_name
        self.module_name = module_name

        self.llm = ChatOpenAI(
            model=model,
            temperature=0
        )

        self.agent = None

    async def initialize(self):

        client = MultiServerMCPClient(
            {
                self.server_name: {
                    "command": "python",
                    "args": [
                        "-m",
                        self.module_name
                    ],
                    "transport": "stdio",
                }
            }
        )

        tools = await client.get_tools()

        self.agent = create_agent(
            model=self.llm,
            tools=tools
        )

    async def ask(self, question: str):

        if self.agent is None:
            await self.initialize()

        response = await self.agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            }
        )

        return response["messages"][-1].content