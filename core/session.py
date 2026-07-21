class Session:

    def __init__(self):

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are Jarvis."
                    "Be concise."
                    "Use tools whenever needed."
                ),
            }
        ]

    def add_user(self, text):

        self.messages.append(
            {
                "role": "user",
                "content": text,
            }
        )

    def add_assistant(self, text):

        self.messages.append(
            {
                "role": "assistant",
                "content": text,
            }
        )