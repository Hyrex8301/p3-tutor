# Agent architecture Resources

## Knowledge

- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
  Introduces the agent loop and the "augmented LLM" (retrieval, tools, memory as augmentations to a base model). Use for: O1 (the loop), O2 (tools), and the framing that the model actively generates its own search queries and decides what to retain.
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Deep, concrete treatment of the context window, "context rot" and the attention budget, compaction, structured note-taking, the memory tool, and just-in-time retrieval, with the Claude Plays Pokémon example. Use for: O3 (context and memory) — this was the primary source for lesson 0001.
- [Claude Platform Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The exact, current rules for what counts toward a context window (system prompt, messages, tool results, tool definitions, output) and how it's billed. Use for: precise facts on context size and cost, O3.
- [Claude Platform Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  Confirms billing is per token, input and output, on every call. Use for: why context size tracks cost, O3.

## Wisdom (Communities)

- [r/AI_Agents](https://www.reddit.com/r/AI_Agents/)
  Large, active, practical community of people building agents, with frequent beginner threads alongside deep technical ones. Use for: real-world sanity checks on architecture choices, framework comparisons, and reliability problems, once Riley has a design to test.
