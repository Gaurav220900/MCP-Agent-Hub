from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from planner.schema import Plan
from registry.agent_registry import agent_registry

load_dotenv()


class Planner:

    def __init__(self):

        llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0
        )

        self.llm = llm.with_structured_output(Plan)

    def _build_system_prompt(self) -> str:
        """
        Build the planner prompt dynamically from all registered agents.
        """

        prompt = """
You are an AI Planner.

Your job is NOT to answer the user's question.

Your ONLY responsibility is to break the user's request into one or more tasks.

Each task must be assigned to exactly one of the available agents.

Available Agents:

"""

        for metadata in agent_registry.all_metadata():

            prompt += f"""
Agent: {metadata.name}

Description:
{metadata.description}

Capabilities:
{", ".join(metadata.capabilities)}

"""

        prompt += """

Rules:

1. Return ONLY structured tasks.
2. Do NOT answer the question.
3. Break compound questions into multiple tasks.
4. Each task should contain only one objective.
5. Use only the available agents listed above.
"""

        return prompt

    async def create_plan(self, question: str, conversation_history: str = ""):

        system_prompt = self._build_system_prompt()

        plan = await self.llm.ainvoke(
            [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": f"""
                        Conversation History

                        {conversation_history}

                        --------------------------

                        Current Question

                        {question}
                        """
                }
            ]
        )

        return plan