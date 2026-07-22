import inspect


class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register(self, func):

        self.tools[func.__name__] = func

        return func

    def schemas(self):

        schemas = []

        for name, func in self.tools.items():

            sig = inspect.signature(func)

            properties = {}
            required = []

            for param in sig.parameters.values():

                properties[param.name] = {
                    "type": "string",
                    "description": f"{param.name}"
                }

                required.append(param.name)

            schemas.append(
                {
                    "type": "function",
                    "function": {
                        "name": name,
                        "description": func.__doc__ or "",
                        "parameters": {
                            "type": "object",
                            "properties": properties,
                            "required": required,
                        },
                    },
                }
            )

        return schemas

    def execute(self, name, arguments):

        func = self.tools.get(name)

        if not func:
            raise ValueError(f"Unknown tool: {name}")

        return func(**arguments)


registry = ToolRegistry()

tool = registry.register