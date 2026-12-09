# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own guidance on the context window as a limited "attention budget", context rot, compaction, structured note-taking, and just-in-time retrieval vs. pre-loading. Use for: objective O3, context and memory, and anything on what to keep in context vs. outside it.
- [Article: "The components of agent memory" (Anthropic Research)](https://www.anthropic.com/research/components-of-agent-memory)
  Anthropic's breakdown of memory as what an agent keeps between sessions (notes, wikis, injected context), distinct from the context window of one session, with worked examples (Pokémon playthrough, a wiki that raised task accuracy from 13% to 48%). Use for: objective O3, memory between sessions, and why notes need upkeep.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The mechanics: everything in a request (system prompt, messages, tool results, tool definitions, output) counts toward the context window and its cost; concrete context window sizes (200k or 1M tokens depending on model); what happens on overflow. Use for: objective O3, why context size affects cost, and precise token/cost mechanics.

## Wisdom (Communities)

- [Context Engineers Discord](https://discord.com/invite/sPkJBdA4JP)
  A community of builders discussing search, retrieval, RAG and context engineering in real systems. Use for: testing a design for what the makerspace assistant keeps in context vs. memory vs. retrieves, against people building similar things.
