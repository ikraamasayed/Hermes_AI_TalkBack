import subprocess

from tools.registry import tool


@tool
def terminal(command: str):
    """Execute a terminal command."""

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode,
    }
