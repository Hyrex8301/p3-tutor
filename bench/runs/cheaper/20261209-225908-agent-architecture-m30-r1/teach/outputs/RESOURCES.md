# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3 (context and memory). Defines context engineering, explains why a bigger context window is not automatically better ("context rot"), and lays out the three ways an agent keeps information beyond one context window: compaction (summarize and restart), structured note-taking / agentic memory (write notes to a file outside context, read them back later), and just-in-time retrieval (keep a reference like a file path and fetch the real content only when needed, "mirrors human cognition... file systems, inboxes, and bookmarks"). Use for: what to keep in context, what to write to notes, when to summarize, when to fetch on demand.
- [Docs: "Context windows" (Claude Platform Docs, Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference. Defines the context window as the model's "working memory" and lists exactly what counts toward it: the system prompt, every message (including tool results, images, documents), the tool definitions, and the model's own output. States the window is fixed per model and that exceeding it is a hard error, not a slow-down. Use for: the precise definition of "context window" and "token", and why cost and context size move together.

## Wisdom (Communities)

- Not yet explored for this objective; a community for agent-architecture design review (e.g. a makerspace/robotics club critique session, or a university AI/ML discussion group) would fit once Riley has a design to test, closer to the first design review in five weeks.

## Gaps

- No source yet on retrieval over a document collection (e.g. embeddings/vector search) at a beginner level. The Anthropic context-engineering article frames retrieval narrowly as "just-in-time" tool calls (file paths, grep-like search) rather than vector search, which is enough for O3 and fits the makerspace assistant's small budget, but a dedicated resource would help if a later lesson goes deeper into search over the machine manuals specifically.
