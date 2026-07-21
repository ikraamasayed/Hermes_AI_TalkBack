from rich.console import Console
from rich.panel import Panel

from core.assistant import Assistant

from config import Settings

print("=" * 40)
print("Provider :", Settings.PROVIDER)
print("Model    :", Settings.MODEL)
print("NVIDIA   :", Settings.NVIDIA_KEY[:10] if Config.NVIDIA_KEY else None)
print("=" * 40)

console = Console()

assistant = Assistant()

console.print(
    Panel.fit(
        "[bold cyan]Jarvis[/bold cyan]\nType 'exit' to quit."
    )
)

while True:

    user = console.input(
        "[bold green]You > [/]"
    )

    if user.lower() in {"exit", "quit"}:
        break

    try:

        reply = assistant.ask(user)

        console.print(
            Panel(
                reply,
                title="Jarvis",
            )
        )

    except Exception as e:

        console.print(
            f"[red]{e}[/]"
        )