# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Anthropic's own engineering guide to context as a finite "attention budget," context rot, and the three main fixes for long-horizon agents: compaction, structured note-taking (agentic memory), and retrieval ("just in time" / progressive disclosure). Use for: deciding what the makerspace assistant keeps in context versus saves as a note versus retrieves on demand; the primary source for lesson 0001.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward a model's context window (system prompt, tool definitions, messages, tool results, thinking, output), current window sizes, what happens when input exceeds the limit, and how tokens relate to cost. Use for: precise mechanics and current numbers when sizing a design.
- [AWS: "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Plain, vendor-neutral walk-through of the retrieval-then-generate pattern: splitting documents, searching for the relevant piece, and handing only that piece to the model alongside the question. Use for: explaining how a tool like `search_manuals` should work under the hood.

## Wisdom (Communities)

- [Anthropic's developer community](https://claude.com/community)
  Anthropic's own hub for people building with Claude. Use for: sanity-checking an architecture decision (what to keep in context, save as a note, or retrieve) against what other small, budget-conscious projects have done.

## Gaps

- No source yet specifically on designing a student-training-record store (a small database versus a flat file) for a low-budget student project; revisit once the booking/training-record design is sketched out.
