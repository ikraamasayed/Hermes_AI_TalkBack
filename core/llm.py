from openai import OpenAI
from config import Settings


class LLM:

    def __init__(self):
        
        provider = Settings.provider().lower()
        print(f"Provider = {provider}")

        self.provider = provider
        provider = Settings.provider().lower()

        if provider == "nim":
            self.client = OpenAI(
                api_key=Settings.nvidia_key(),
                base_url="https://integrate.api.nvidia.com/v1",
            )
        
        elif provider == "openai":

            self.client = OpenAI(
                api_key=Settings.OPENAI_KEY
            )

        elif provider == "openrouter":

            self.client = OpenAI(
                api_key=Settings.OPENROUTER_KEY,
                base_url="https://openrouter.ai/api/v1",
            )

        elif provider == "ollama":

            self.client = OpenAI(
                api_key="ollama",
                base_url=f"{Settings.OLLAMA_URL}/v1",
            )

        elif provider == "lmstudio":

            self.client = OpenAI(
                api_key="lmstudio",
                base_url=Settings.LMSTUDIO_URL,
            )

        elif provider == "nim":

            self.client = OpenAI(
                api_key=Settings.NVIDIA_KEY,
                base_url="https://integrate.api.nvidia.com/v1",
            )

        else:
            raise ValueError(f"Unknown provider: {provider}")

    def chat(self, messages):

        response = self.client.chat.completions.create(
            model=Settings.MODEL,
            messages=messages,
        )

        return response.choices[0].message.content