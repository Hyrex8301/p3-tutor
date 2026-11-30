# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own explanation of the context window as an attention budget, "context rot" as that budget degrades, just-in-time retrieval versus loading everything upfront, and note-taking as memory kept outside the context window. Use for: O3 (context and memory), and later, any lesson on retrieval or context management strategy.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The mechanics: what counts toward the context window (system prompt, every message, tool results, tool definitions, the output), how it grows turn by turn within one conversation, and what happens when a request overflows it. Use for: O3, and for grounding "tokens" and request cost in something concrete.

## Wisdom (Communities)

- Local: Riley's senior design team's weekly working session.
  Use for: sketching the context / retrieval / memory split for a real makerspace-assistant request and having teammates poke holes in it before a design review. No link needed; it's the team itself.
