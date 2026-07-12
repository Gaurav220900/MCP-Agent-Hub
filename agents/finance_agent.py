from agents.base_agent import BaseAgent

class FinanceAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            server_name="finance",
            module_name="servers.finance_server"
        )