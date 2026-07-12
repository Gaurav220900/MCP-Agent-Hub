from dataclasses import dataclass

from agents.base_agent import BaseAgent


@dataclass
class AgentMetadata:
    name: str
    description: str
    capabilities: list[str]
    instance: BaseAgent