import asyncio

import agents.hr_agent
import agents.travel_agent

from planner.planner import Planner
from executor.executor import Executor
from synthesizer.synthesizer import Synthesizer


async def main():

    planner = Planner()

    executor = Executor()

    synthesizer = Synthesizer()

    question = "What's Ravi Kumar's salary and what's the weather in Delhi?"

    plan = await planner.create_plan(question)

    results = await executor.execute(plan)

    answer = await synthesizer.generate(
        question,
        results
    )

    print(answer)


asyncio.run(main())