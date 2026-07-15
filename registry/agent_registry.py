from importlib import metadata
from typing import Dict

from agents.base_agent import BaseAgent
from registry.agent_metadata import AgentMetadata


class AgentRegistry:

    def __init__(self):

        self._agents: Dict[str, BaseAgent] = {}

    def register(self, metadata: AgentMetadata):
        self._agents[metadata.name] = metadata

    def get_instance(self, name: str):

        metadata = self._agents[name]

        if metadata.instance is None:
            metadata.instance = metadata.agent_class()

        return metadata.instance

    def get_metadata(self, name: str):

        return self._agents.get(name)

    def all_metadata(self):

        return list(self._agents.values())

    def list_agents(self):

        return list(self._agents.keys())
    

agent_registry = AgentRegistry()