# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Defines the context window as the finite set of tokens an LLM sees per call, explains "context rot" and the attention budget, and covers compaction, structured note-taking (agentic memory), just-in-time retrieval and sub-agent architectures with concrete examples from Claude Code. Use for: anything about what an agent keeps in context, what it writes to memory, and how it looks things up on demand rather than loading everything upfront.
- [AWS Prescriptive Guidance: "Understanding Retrieval Augmented Generation"](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/what-is-rag.html)
  Defines RAG, and explains embeddings, chunking and vector-store similarity search in plain terms, with "a company's internal documents" as the running example. Use for: how an assistant finds the right page in a long manual (chunking, embeddings, similarity search) rather than reading the whole manual every time.

## Wisdom (Communities)

- [Claude Developer Community](https://claude.com/community)
  Anthropic's official community for people building with Claude and Claude Code: agent design, tool use and production tradeoffs. Use for: sanity-checking an agent/memory design, such as the makerspace assistant's context and memory choices, against what other builders have tried.

## Gaps

- No source yet on sizing a context window against a real token/dollar budget (cost per request), which the mission's small-budget constraint will need before the architecture-choice lessons.
