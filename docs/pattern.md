# The MCP tool registry pattern

## Where the pattern comes from

Nirmeet Rao built ephe, his MCP platform, presented on his portfolio at nirmeetrao.com. Work in that space means giving a model a set of tools it can call, and each tool needs a name the caller can use, a description the model and the reader can understand, and a clear statement of the inputs a call must supply.

The registry is the step that enforces that shape before a session starts. Without it, naming collisions and missing descriptions surface only when a call fails. With it, those faults are caught at registration time, when the fix is cheap and the record of what went wrong is complete.

## The registry record

A registry record holds a tool name, a description, a list of inputs, and the function that runs when the tool is called. Each input holds a field name and a type name. In the demo the allowed type list is string, number, and boolean, and that list is fixed in advance by the registry itself.

A call holds a tool name and a set of arguments. The registry checks the name against its records and checks the arguments against the input list before it runs any tool code.

## The five rules

1. Names are unique. A tool whose name is already registered is rejected and the rejection is recorded, so a later tool cannot replace an earlier one by accident.
2. A description is required. A tool with an empty description is rejected, because a caller should never have to guess what a tool does.
3. Input types come from a fixed list. An input whose type sits outside that list is rejected, so every registered tool speaks the same small vocabulary of types.
4. Unknown tools cannot be called. A call naming a tool that was never registered is rejected and recorded, and no tool code runs.
5. Required inputs are checked before dispatch. A call missing a required input is rejected before the tool runs, so a tool never has to defend itself against an incomplete call.

## Design principles

1. Fail at registration, not at call time. A fault caught when a tool is registered costs one clear rejection. The same fault caught mid session costs a broken interaction.
2. Rejection is information. The rejected list, with reasons, tells the builder exactly what to fix: rename one tool, write one description, or correct one input type.
3. A registry is a narrow claim. It proves that names are unique, descriptions exist, and calls carry their required inputs. It does not prove a tool does its job well. That judgment stays with testing and with human review.
4. The registered list stays visible in the output. Printing the tool names with each run makes the available surface easy to check at a glance.

## What the demo shows, and what it does not show

The demo shows the pattern at miniature scale: 6 invented tool definitions, 3 accepted and 3 rejected at registration, 3 completed calls, and 2 rejected calls, one for a missing input and one for an unknown tool. It does not show a real MCP server, real transport, real authentication, or the ephe product, and it claims no reliability or usage result. It is a reference implementation of the pattern, written in plain Python with no external packages.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
