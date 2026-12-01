# Agent Architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for Lesson 1 (O3). From the team that builds Claude's own agent tooling: context as a finite, precious resource; "context rot" as token count grows; just-in-time retrieval vs. loading everything up front. Use for: context window, retrieval, and the cost tradeoffs behind both.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official, precise mechanics: what counts toward the window (system prompt, messages, tool results, tool definitions, output), how it grows turn by turn within a run, and what happens on overflow. Use for: exact definitions, token accounting, context-window sizes.
- [Claude Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A real, working implementation of notes-as-memory: files an agent writes and reads across separate sessions, plus the "multisession" pattern (write progress at session end, read it back at session start). Use for: notes/memory, and anything about what actually bridges two sessions.
- [AWS: "What is RAG (Retrieval-Augmented Generation)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Vendor-neutral, three-step explanation of retrieval (retrieve, augment, generate). Use for: a simple first explanation of retrieval, independent of any one provider.

## Wisdom (Communities)

- [Official Anthropic Discord](https://discord.com/invite/anthropic)
  Large, active server with channels on agents, tool use, and production integrations; builders compare tradeoffs between capability, cost, and design choices. Use for: sanity-checking a context/memory design before a review, comparing how others split retrieval from notes.

## Gaps

- No source yet specifically on evaluating or debugging a retrieval system (e.g. when search returns the wrong chunk). Worth finding before a lesson that goes deeper into retrieval quality.
