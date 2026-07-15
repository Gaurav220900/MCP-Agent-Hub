import asyncio

from agents.base_agent import BaseAgent
from registry.decorators import register_agent

@register_agent(
    name="hr",
    description="Handles employee information, salary, leave balance and managers.",
    capabilities=[
        "employee",
        "salary",
        "leave",
        "manager",
        "department",
        "designation"
    ]
)

class HRAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            server_name="hr",
            module_name="servers.hr_server"
        )


async def main():

    agent = HRAgent()

    while True:

        question = input("You : ")

        if question.lower() == "exit":
            break

        print(await agent.ask(question))
        print()


if __name__ == "__main__":
    asyncio.run(main())