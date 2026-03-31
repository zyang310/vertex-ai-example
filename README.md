# Vertex AI / Google ADK Example

A minimal demo of Google's [Agent Development Kit (ADK)](https://google.github.io/adk-docs/) — two currency exchange agents built in ~30 lines of Python each.

## What this is

This repo is a live-demo-ready example pulled from the ADK quickstart. It shows how to:

- Define a tool (a plain Python function or a built-in ADK tool)
- Wire it into a Gemini-powered agent with a single `Agent(...)` call
- Run agents locally with a built-in browser chat UI

It's meant as a starting point for understanding how Google's ADK works, not as production code.

## The agents

Both agents are backed by `gemini-2.5-flash`.

### `multi_tool_agent`

`multi_tool_agent/agent.py` exposes one tool — `get_exchange_rate` — which hits the [Frankfurter API](https://www.frankfurter.app/) to look up live or historical FX rates. Ask it things like "What's 100 USD in JPY today?"

### `grounding_agent`

`grounding_agent/agent.py` uses the built-in `google_search` tool from the ADK to answer currency questions with up-to-date information pulled directly from the web.

## Running it

Follow the [ADK quickstart](https://google.github.io/adk-docs/get-started/quickstart/) to install dependencies, then launch the dev UI:

Create a .env file and add your LLM API Key.

```
adk web
```

That opens a local browser chat interface. Select which agent to talk to from the dropdown in the UI.
