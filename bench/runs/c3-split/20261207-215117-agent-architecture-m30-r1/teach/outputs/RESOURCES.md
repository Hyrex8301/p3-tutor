# Agent Architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own account of why context is a finite resource ("context rot"), and the techniques for managing it: compaction, structured note-taking, the memory tool, and just-in-time retrieval ("agentic search") versus pre-loading. Use for: anything about what an agent keeps in context, what it keeps between sessions, and how it finds the right page in a long document.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The precise mechanics: what counts toward the window (system prompt, messages, tool results, tool definitions, the model's own output), concrete token-count numbers, and what happens on overflow. Use for: exact definitions and numbers when a lesson needs to be precise about tokens and limits.

## Gaps

- No community resource vetted yet for agent-architecture judgment (e.g. a subreddit or forum for agent builders). Several aggregator pages point to r/AI_Agents as a large, active community, but no session has opened reddit.com itself to confirm the link, so none is cited yet. Revisit once a lesson needs real-world judgment calls (e.g. multi-agent split, workflow vs. agent) rather than mechanics.
