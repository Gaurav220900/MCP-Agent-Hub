from memory.schema import Message


class ConversationMemory:

    def __init__(self):

        self.messages: list[Message] = []

    def add_user_message(
        self,
        message: str
    ):

        self.messages.append(
            Message(
                role="user",
                content=message
            )
        )

    def add_assistant_message(
        self,
        message: str
    ):

        self.messages.append(
            Message(
                role="assistant",
                content=message
            )
        )

    def get_history(
    self,
    limit: int = 6
    ):

        return self.messages[-limit:]
    
    def build_context(
    self,
    limit: int = 6
    ):

        history = self.get_history(limit)

        context = ""

        for message in history:

            context += (
                f"{message.role.upper()}: "
                f"{message.content}\n"
            )

        return context
    

memory = ConversationMemory()