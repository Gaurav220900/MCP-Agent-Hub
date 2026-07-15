import importlib
import pkgutil
import agents


class AgentLoader:

    @staticmethod
    def load_agents():

        for _, module_name, _ in pkgutil.iter_modules(agents.__path__):
            print(module_name)
            # Skip base and supervisor
            if module_name in [
                "base_agent",
                "__init__"
            ]:
                continue

            importlib.import_module(
                f"agents.{module_name}"
            )