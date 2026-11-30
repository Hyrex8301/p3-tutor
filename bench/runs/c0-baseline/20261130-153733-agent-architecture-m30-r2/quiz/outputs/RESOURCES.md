# Agent architecture Resources

## Knowledge

- [Article: "Building Effective Agents" by Erik S. and Barry Zhang (Anthropic Engineering)](https://www.anthropic.com/research/building-effective-agents)
  Defines workflows (LLMs and tools orchestrated through predefined code paths) versus agents (LLMs that dynamically direct their own process and tool use), gives the five workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), and states the tradeoffs: workflows are predictable, cheap and easy to debug; agents are flexible but cost more and can compound errors. Use for: O4 (workflows vs agents, who owns control flow, and when a fixed workflow beats an agent), and for the five workflow patterns by name.

## Gaps

- No source yet specifically on context window limits, token cost, or memory/retrieval design for long manuals — needed for the mission's context-and-memory step, next after O4.
