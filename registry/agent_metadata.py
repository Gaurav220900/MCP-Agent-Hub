from dataclasses import dataclass
from typing import Type

from agents.base_agent import BaseAgent


@dataclass
class AgentMetadata:
    name: str
    description: str
    capabilities: list[str]
    agent_class: Type[BaseAgent]
    instance: BaseAgent | None = None