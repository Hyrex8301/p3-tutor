# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own engineering guidance on managing a model's context: why longer context degrades (context rot), and the two techniques this workspace uses for memory &mdash; structured note-taking and just-in-time retrieval. Use for: anything about what to keep in context vs. outside it.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The exact mechanics: what counts toward the context window (system prompt, tool definitions, every message and tool result), how it grows turn by turn, and how it's billed. Use for: tokens, cost, and what a context window technically contains.
- [Claude Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, ready-made pattern for letting an assistant read and write memory files that persist across sessions, plus a worked "multisession" pattern for recovering state in a new session. Use for: how to actually build cross-session memory once Riley is writing code that calls a model.

## Wisdom (Communities)

- [Claude developer community](https://claude.com/community)
  Anthropic's official hub for people building with Claude, including its Discord. Use for: sanity-checking an architecture decision (e.g. a memory/retrieval/live-tool-call split) with other builders before a design review.

## Gaps

- No source yet on chunking or indexing long documents for retrieval in practice (how to actually split a manual into searchable pieces). Worth finding before Riley designs `search_manuals` for real.
