import asyncio

from planner.schema import Plan
from registry.agent_registry import agent_registry

from executor.schema import (
    ExecutionResult,
    ExecutionResults,
)


class Executor:

    def __init__(self):
        pass

    async def _execute_task(self, task):

        agent = agent_registry.get_instance(task.agent)

        if agent is None:
            return ExecutionResult(
                agent=task.agent,
                task=task.task,
                response="No agent registered."
            )

        response = await agent.ask(task.task)

        return ExecutionResult(
            agent=task.agent,
            task=task.task,
            response=response
        )

    async def execute(self, plan: Plan):

        coroutines = [
            self._execute_task(task)
            for task in plan.tasks
        ]

        results = await asyncio.gather(
            *coroutines,
            return_exceptions=True
        )

        execution_results = []

        for result in results:

            if isinstance(result, Exception):

                execution_results.append(
                    ExecutionResult(
                        agent="unknown",
                        task="unknown",
                        response=f"Execution failed: {result}"
                    )
                )

            else:

                execution_results.append(result)

        return ExecutionResults(
            results=execution_results
        )