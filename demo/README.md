# Demo: MCP tool registry

A small reference demo of a registry step for MCP style tools: each tool is registered once with a unique name, a description, and a named list of required inputs, and calls are checked against that record before any tool code runs.

## How to run it

From the repository root, or from this folder:

```
python3 demo/tool_registry_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 6 invented tool definitions into the registry, covering an addition tool, a greeting tool, and a boolean toggle tool, plus one duplicate name, one tool with no description, and one tool with an input type outside the allowed list.
2. It accepts 3 tools and rejects 3 registrations, one for a duplicate name, one for a missing description, and one for an unknown input type.
3. It completes 3 calls and prints their results, a sum of 5, a greeting for a sample name, and a flipped boolean.
4. It rejects a call with a missing input and a call to a tool that was never registered.
5. It reports the registered tool names and every rejection reason, and all of its built in checks pass.

## What it printed when it was tested

Tools received 6, tools accepted 3, and registrations rejected 3. Registered tools add_numbers, greet, and toggle. Call results 5, Hello Sample, and False. Calls completed 3. Rejection reasons duplicate tool, missing description, unknown input type, missing input, and unknown tool. All checks passed.

## What the sample data is

Every tool, name, and value in `tool_registry_demo.py` is invented sample data written only to exercise the pattern. Nothing here is a real tool, a real session, a real user, or a real product behaviour. A real system would add transport, authentication, permissions, and live tool implementations. None of that is modeled here.

## Files

1. `tool_registry_demo.py`: the demo. The allowed type list, the sample tools, the registry, the rejection rules, and the built in assertions.
2. `README.md`: this file.
