import asyncio

from dotenv import load_dotenv

from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from agents.hr_agent import HRAgent
from agents.travel_agent import TravelAgent

load_dotenv()


class SupervisorAgent:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0
        )

        self.hr = HRAgent()
        self.travel = TravelAgent()

        self.agent = None

    async def initialize(self):

        hr = self.hr
        travel = self.travel

        @tool
        async def ask_hr(question: str):
            """
            Ask the HR specialist.
            Use this for salary, employees,
            managers, departments and leaves.
            """
            return await hr.ask(question)

        @tool
        async def ask_travel(question: str):
            """
            Ask the Travel specialist.
            Use this for weather,
            forecasts and temperature.
            """
            return await travel.ask(question)

        self.agent = create_agent(
            model=self.llm,
            tools=[
                ask_hr,
                ask_travel
            ]
        )

    async def ask(self, question):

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
    
async def main():

    supervisor = SupervisorAgent()

    while True:

        question = input("You : ")

        if question.lower() == "exit":
            break

        answer = await supervisor.ask(question)

        print("\nSupervisor :", answer)
        print()

if __name__ == "__main__":
    asyncio.run(main())