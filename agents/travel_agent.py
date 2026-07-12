import asyncio

from agents.base_agent import BaseAgent


class TravelAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            server_name="travel",
            module_name="servers.weather_server"
        )


async def main():

    agent = TravelAgent()

    while True:

        question = input("You : ")

        if question.lower() == "exit":
            break

        print(await agent.ask(question))
        print()


if __name__ == "__main__":
    asyncio.run(main())