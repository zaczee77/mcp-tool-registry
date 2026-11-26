"""Reference demo: a small registry for MCP style tools.

Every sample tool and value in this file is invented.
The demo models a registry step that sits in front of tool dispatch:
each tool is registered once, with a name, a description, and a list
of required inputs, and calls are checked before they run.
It is not a real MCP server and it makes no claim about real usage.
"""

ALLOWED_TYPES = ["string", "number", "boolean"]


class ToolRegistry:
    def __init__(self, allowed_types):
        self.allowed_types = list(allowed_types)
        self.tools = {}
        self.rejected = []
        self.calls = []

    def register(self, name, description, inputs, handler):
        if name in self.tools:
            self.rejected.append((name, "duplicate tool"))
            return False
        if not description or not description.strip():
            self.rejected.append((name, "missing description"))
            return False
        for field, field_type in inputs:
            if field_type not in self.allowed_types:
                self.rejected.append((name, "unknown input type"))
                return False
        self.tools[name] = {
            "description": description,
            "inputs": list(inputs),
            "handler": handler,
        }
        return True

    def call(self, name, args):
        if name not in self.tools:
            self.rejected.append((name, "unknown tool"))
            return None
        tool = self.tools[name]
        for field, field_type in tool["inputs"]:
            if field not in args:
                self.rejected.append((name, "missing input"))
                return None
        result = tool["handler"](args)
        self.calls.append((name, result))
        return result

    def list_tools(self):
        return sorted(self.tools.keys())


def add_numbers(args):
    return args["a"] + args["b"]


def greet(args):
    return "Hello " + args["name"]


def toggle(args):
    return not args["enabled"]


SAMPLE_TOOLS = [
    ("add_numbers", "Add two numbers and return the sum",
     [("a", "number"), ("b", "number")], add_numbers),
    ("greet", "Return a greeting for a named person",
     [("name", "string")], greet),
    ("toggle", "Flip a boolean value",
     [("enabled", "boolean")], toggle),
    ("greet", "A second greeting tool with the same name",
     [("name", "string")], greet),
    ("silent_tool", "", [("name", "string")], greet),
    ("typed_tool", "A tool with an input type outside the allowed list",
     [("when", "date")], greet),
]


def main():
    registry = ToolRegistry(ALLOWED_TYPES)
    received = 0
    for name, description, inputs, handler in SAMPLE_TOOLS:
        received += 1
        registry.register(name, description, inputs, handler)

    accepted = len(registry.tools)
    rejected_at_register = len(registry.rejected)

    results = []
    results.append(registry.call("add_numbers", {"a": 2, "b": 3}))
    results.append(registry.call("greet", {"name": "Sample"}))
    results.append(registry.call("toggle", {"enabled": True}))
    missing = registry.call("greet", {})
    unknown = registry.call("missing_tool", {})

    print("Tools received: %d" % received)
    print("Tools accepted: %d" % accepted)
    print("Registrations rejected: %d" % rejected_at_register)
    print("Registered tools: %s" % ", ".join(registry.list_tools()))
    print("Call results: %s" % results)
    print("Calls completed: %d" % len(registry.calls))
    reasons = []
    for name, reason in registry.rejected:
        if reason not in reasons:
            reasons.append(reason)
    print("Rejection reasons: %s" % ", ".join(reasons))

    assert received == 6
    assert accepted == 3
    assert rejected_at_register == 3
    assert registry.list_tools() == ["add_numbers", "greet", "toggle"]
    assert results == [5, "Hello Sample", False]
    assert missing is None
    assert unknown is None
    assert len(registry.calls) == 3
    assert len(registry.rejected) == 5
    print("All checks passed.")


if __name__ == "__main__":
    main()
