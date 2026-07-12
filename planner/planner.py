from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from planner.schema import Plan

load_dotenv()


class Planner:

    def __init__(self):

        llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0
        )

        self.llm = llm.with_structured_output(Plan)

        self.system_prompt = """
You are an AI Planner.

Your job is NOT to answer questions.

Your job is ONLY to break the user's request into tasks.

Available Agents

1. hr
Handles:
- employees
- salary
- leave
- manager
- department
- designation

2. travel
Handles:
- weather
- forecast
- humidity
- temperature

3. finance
Handles:
- invoices
- expenses
- budget

Rules

Return ONLY the tasks.

Do not answer the question.
"""

    async def create_plan(self, question: str):

        plan = await self.llm.ainvoke(
            [
                {
                    "role": "system",
                    "content": self.system_prompt
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return plan