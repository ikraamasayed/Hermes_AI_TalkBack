from openai import OpenAI
from config import settings
import tools

from tools.registry import registry

class LLM:

    def __init__(self):

        provider = settings.provider.lower()

        print(f"Provider = {provider}")

        if provider == "nim":
            self.client = OpenAI(
                api_key=settings.nvidia_key,
                base_url="https://integrate.api.nvidia.com/v1",
            )

        else:
            raise ValueError(f"Unsupported provider: {provider}")

    def chat(self, messages):

        response = self.client.chat.completions.create(
    model=settings.model,
    messages=messages,
    tools=registry.schemas(),
)
        print(response.choices[0].message)
        message = response.choices[0].message

        if message.tool_calls:

            tool_call = message.tool_calls[0]

            import json

            args = json.loads(tool_call.function.arguments)

            result = registry.execute(
                tool_call.function.name,
                args,
            )

            return str(result)

        from core.tool_parser import parse_tool

        tool = parse_tool(message.content)

        if tool:

            name = tool.pop("tool")

            result = registry.execute(name, tool)

            return str(result)

        return message.content
        

    def stream(self, messages):

        stream = self.client.chat.completions.create(
            model=settings.model,
            messages=messages,
            stream=True,
        )

        for chunk in stream:

            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta

            if delta.content:
                yield delta.content