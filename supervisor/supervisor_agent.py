from dotenv import load_dotenv

from loader.agent_loader import AgentLoader

from planner.planner import Planner
from executor.executor import Executor
from synthesizer.synthesizer import Synthesizer
import asyncio
from memory.conversation_memory import memory

load_dotenv()

# Load all plugins
AgentLoader.load_agents()


class SupervisorAgent:

    def __init__(self):

        self.planner = Planner()
        self.executor = Executor()
        self.synthesizer = Synthesizer()

    async def ask(self, question: str):

        # Step 1
        plan = await self.planner.create_plan(
            question,
            memory.build_context()                                  
        )

        # Step 2
        execution_results = await self.executor.execute(plan)

        # Step 3
        answer = await self.synthesizer.generate(
            question,
            execution_results
        )

        return answer
    
async def main():

    supervisor = SupervisorAgent()

    while True:

        question = input("You : ")
        memory.add_user_message(question)
        if question.lower() == "exit":
            break

        answer = await supervisor.ask(question)
        memory.add_assistant_message(answer)
        print("\nSupervisor :", answer)
        print()

if __name__ == "__main__":
    asyncio.run(main())