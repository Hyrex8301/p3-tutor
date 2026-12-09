# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Official engineering writeup on why context is a finite, decaying resource ("context rot"), and the three fixes: compaction, structured note-taking (memory outside the context window), and sub-agents. Use for: the context window, why bigger isn't always better, and notes-as-memory.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference on exactly what counts toward the context window (system prompt, every message, tool results, tool definitions, output) and what happens at the limit. Use for: the mechanics of tokens, cost, and what a model call actually sees.
- [Guide: "What is RAG?" (AWS)](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Cloud-provider explainer on retrieval-augmented generation: converting documents to a searchable store, retrieving the relevant pieces, and adding them to the prompt. Use for: retrieval as a form of memory, and why it beats stuffing a whole manual into context.

## Wisdom (Communities)

- [r/AI_Agents](https://www.reddit.com/r/AI_Agents/)
  Large, active subreddit for people building agentic systems, with frequent threads on memory, context management and framework choices. Use for: sanity-checking an architecture decision (like what to keep in context vs. save to a file) against what other builders have hit in practice.
