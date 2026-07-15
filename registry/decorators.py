from registry.agent_registry import agent_registry
from registry.agent_metadata import AgentMetadata


def register_agent(
    name: str,
    description: str,
    capabilities: list[str]
):

    def decorator(cls):

        metadata = AgentMetadata(
            name=name,
            description=description,
            capabilities=capabilities,
            agent_class=cls      # <-- Store class, not instance
        )

        agent_registry.register(metadata)

        return cls

    return decorator