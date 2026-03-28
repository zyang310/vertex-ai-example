# Vertex AI / Google ADK Example

A minimal demo of Google's [Agent Development Kit (ADK)](https://google.github.io/adk-docs/) — a currency exchange agent built in ~30 lines of Python.

## What this is

This repo is a live-demo-ready example pulled from the ADK quickstart. It shows how to:

- Define a tool (a plain Python function that fetches exchange rates)
- Wire it into a Gemini-powered agent with a single `Agent(...)` call
- Run the agent locally with a built-in browser chat UI

It's meant as a starting point for understanding how Google's ADK works, not as production code.

## The agent

The agent (`multi_tool_agent/agent.py`) exposes one tool — `get_exchange_rate` — which hits the [Frankfurter API](https://www.frankfurter.app/) to look up live or historical FX rates. The agent is backed by `gemini-2.0-flash` and answers natural-language questions like "What's 100 USD in JPY today?"

## Running it

Follow the [ADK quickstart](https://google.github.io/adk-docs/get-started/quickstart/) to install dependencies and launch the dev UI:

```
adk web
```

That opens a local browser chat interface where you can talk to the agent directly.
