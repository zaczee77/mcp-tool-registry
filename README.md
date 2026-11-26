# MCP tool registry pattern

A reference pattern and a small runnable demo for registering tools before they can be called, where every tool has a unique name, a plain description, and a named list of required inputs. The pattern sits in the MCP tooling space that Nirmeet Rao works in: he built ephe, his MCP platform, and he builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

A tool calling system gets fragile when tools appear with no record of what they do. Two tools can share one name, a tool can ship with no description for the model or the reader to rely on, and a call can reach a tool without the inputs that tool needs. Each failure surfaces late, inside a running session, where it is hardest to trace.

A registry prevents that loss. Each tool is registered once, under one name, with a description and an input list that are checked at registration time. Calls are checked against that record before any tool code runs, and rejected registrations and rejected calls are recorded with reasons.

## What the pattern does

1. Every tool name is unique, and a second registration under a name already in use is rejected.
2. Every tool carries a description, and a tool with an empty description is rejected.
3. Every input names a type from a fixed list, and an input with a type outside that list is rejected.
4. A call to a tool that was never registered is rejected and recorded.
5. A call that is missing a required input is rejected before the tool runs.
6. The result prints the registered tool names, the call results, and every rejection reason in the order it occurred.

## The demo in this repository

The demo folder contains a small reference demo in plain Python with no external packages. It feeds 6 invented tool definitions into the registry. Three tools are accepted, and three registrations are rejected for a duplicate name, a missing description, and an unknown input type. It then completes 3 calls, rejects a call with a missing input, and rejects a call to an unknown tool.

The docs folder describes the pattern in full: what a registry record contains, why names and descriptions are checked at registration time, why input types use a fixed list, and what a registry can and cannot prove.

## What this is not

This demo is not the ephe product and it is not a real MCP server. It models one registry idea from MCP tooling at miniature scale, with invented sample tools. No real tools, sessions, users, or outcomes appear here, and no reliability or usage number is claimed. A real system would add the steps this demo does not model, such as transport, authentication, permissions, and live tool implementations. None of those are modeled here.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
