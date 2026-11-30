# Agent architecture: Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Anthropic's applied AI team on the "attention budget" and "context rot," compaction (summarizing a near-full session and reinitiating with the summary), structured note-taking/agentic memory (notes written outside the context window and read back in later, including the Claude-plays-Pokémon example), and "just in time" retrieval versus pre-loading. Use for: anything about what to keep in context versus what to fetch or save outside it.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The precise technical definition of the context window, exactly what counts toward it (system prompt, messages, tool results, tool definitions, the model's own output), how tokens accumulate turn by turn in a multi-step or tool-using conversation, and what happens when a request exceeds the limit. Use for: precise claims about what costs tokens and what a model call actually sees.
- [Vectorize: "Your 1M-Token Context Window Is Not Memory"](https://hindsight.vectorize.io/blog/2026/07/22/context-window-is-not-memory)
  Short, plain-language piece using the RAM-versus-disk analogy for context window versus persistent memory. Use for: explaining to a beginner why nothing survives between sessions without deliberate storage.

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/anthropic)
  Active community of people building agents and tools with Claude; channels on tool design, agent architecture and context/memory strategy. Use for: sanity-checking a tool or memory design before a design review.

## Gaps

- No source yet specifically on workflows versus agents, or on when splitting work across multiple agents pays off (next in the mission after context and memory). Search for this before teaching those objectives.
