from core.llm import LLM
from core.session import Session


class Assistant:

    def __init__(self):

        self.session = Session()
        self.llm = LLM()

    def ask(self, text):

        self.session.add_user(text)

        answer = self.llm.chat(self.session.messages)

        self.session.add_assistant(answer)

        return answer

    def stream(self, text):

        self.session.add_user(text)

        full_response = ""

        for token in self.llm.stream(self.session.messages):

            full_response += token
            yield token

        self.session.add_assistant(full_response)