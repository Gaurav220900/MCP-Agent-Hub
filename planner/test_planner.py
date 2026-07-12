import asyncio

from planner.planner import Planner


async def main():

    planner = Planner()

    plan = await planner.create_plan(
        "What's Ravi Kumar's salary and what's the weather in Delhi?"
    )

    print(plan)


asyncio.run(main())