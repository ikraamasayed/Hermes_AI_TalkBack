from rich.console import Console
from rich.panel import Panel

from core.assistant import Assistant

from config import settings
from voice.microphone import Microphone

mic = Microphone()

print("Recording...")

audio = mic.record(5)

print(audio.shape)

print("=" * 40)
print("Provider :", settings.provider)
print("Model    :", settings.model)
print("NVIDIA   :", settings.nvidia_key[:10] if settings.nvidia_key else None)
print("=" * 40)

console = Console()

assistant = Assistant()

console.print(
    Panel.fit(
        "[bold cyan]Jarvis[/bold cyan]\nType 'exit' to quit."
    )
)
from rich.console import Console

console = Console()

while True:

    user = console.input("[bold green]You > [/]").strip()

    if user.lower() in {"exit", "quit"}:
        break

    console.print("[bold cyan]Jarvis > [/]", end="")

    try:

        for token in assistant.stream(user):
            console.print(token, end="")

        console.print()

    except Exception as e:
        console.print(f"\n[red]{e}[/]")