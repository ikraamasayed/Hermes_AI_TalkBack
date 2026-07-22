import json


def parse_tool(content: str):
    try:
        data = json.loads(content)
    except Exception:
        return None

    if "tool" not in data:
        return None

    tool = data.pop("tool")
    return tool, data