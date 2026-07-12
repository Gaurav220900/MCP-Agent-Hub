from registry.agent_registry import agent_registry
from registry.agent_metadata import AgentMetadata


def register_agent(name: str, description: str, capabilities: list[str]):

    def decorator(cls):

        # Create the agent instance
        instance = cls()

        # Register it
        metadata = AgentMetadata(
            name=name,
            description=description,
            capabilities=capabilities,
            instance=instance
        )

        agent_registry.register(metadata)

        # Return the original class
        return cls

    return decorator