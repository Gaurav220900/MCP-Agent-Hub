from typing import Dict

from agents.base_agent import BaseAgent
from registry.agent_metadata import AgentMetadata


class AgentRegistry:

    def __init__(self):

        self._agents: Dict[str, BaseAgent] = {}

    def register(self, metadata: AgentMetadata):
        self._agents[metadata.name] = metadata

    def get(self, name: str):

        return self._agents.get(name)

    def get_metadata(self, name: str):

        return self._agents.get(name)

    def all_metadata(self):

        return list(self._agents.values())

    def list_agents(self):

        return list(self._agents.keys())
    

agent_registry = AgentRegistry()