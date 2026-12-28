<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Shali, software engineer. A request becomes a plan, is confirmed once, and its steps are done." src="assets/header-light.svg" width="100%">
</picture>

I write the backend, connect it to a language model, and build the screen people use it on. Most of my work now is AI assistants that act inside business software: they read data, prepare a change, and wait for a person to confirm it.

## What I work with

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="The layers I work on: screen, API, agent, jobs and data" src="assets/stack-light.svg" width="100%">
</picture>

| Area | Tools | What I do with them |
| --- | --- | --- |
| **AI agents** | LangGraph, MCP, FastMCP | Agents that plan several steps and call tools. A change to data is confirmed by a person first. |
| **Backend** | Python, FastAPI, Django, DRF, Pydantic | APIs with typed input, clear errors and access checks. |
| **Data** | PostgreSQL, SQLAlchemy, Redis | Data models, queries and short-lived state. |
| **Background work** | Celery, Redis | Long jobs run outside the request, so nobody waits for them. |
| **Frontend** | React, TypeScript, Tailwind, Vite | Chat and form screens, with live answers, light and dark. |
| **Bots** | aiogram | Telegram bots backed by a database. |
| **Checks** | pytest, evals, Docker | Tests for the code, and repeated evals for what the model answers. |

## What I have built

- **An AI assistant for business software.** One request can become several steps across different apps, shown on one card and confirmed once.
- **MCP servers.** Tools that let an agent work with tasks, documents and meetings, each checking what the person is allowed to do.
- **A task engine for agents.** Celery and Redis behind an MCP server, for jobs too long for one call.
- **Telegram bots and web apps** in aiogram, Django, FastAPI and React.

## How I work

- Measure first, then fix. A change to a prompt is tested like a change to code.
- The simplest thing that works, with no extra parts.
- The person stays in control of what the software does for them.

Most of my code is in private repositories.
