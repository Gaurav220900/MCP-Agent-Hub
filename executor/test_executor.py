import asyncio

from planner.planner import Planner
from executor.executor import Executor


async def main():

    planner = Planner()

    executor = Executor()

    plan = await planner.create_plan(
        "What's Ravi Kumar's salary and what's the weather in Delhi?"
    )

    results = await executor.execute(plan)

    print(results)

    


asyncio.run(main())