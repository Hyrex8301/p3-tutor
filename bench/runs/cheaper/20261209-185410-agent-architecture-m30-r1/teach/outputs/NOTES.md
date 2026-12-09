# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-12-09: taught lesson 0001 (`lessons/0001-context-and-memory.html`, objective O3, 30 minutes): tokens, the context window as a fixed per-request budget, how context accumulates and costs more step by step within a session, context rot and compaction, memory as what's deliberately saved and reloaded across sessions, and retrieval as fetching one relevant piece of a large source just-in-time rather than preloading it. Grounded throughout in the makerspace assistant (calendar checks, student certification, machine manuals). Quiz 0002 is ready on this objective, not yet taken. Cheat sheet at `cheatsheets/context-and-memory.html`.
  This covers "has heard the words token and context window but cannot say what they limit or why" and "has not met memory, retrieval" from the prior notes — those are taught now, but not yet shown as understood, so no learning record yet; that's what quiz 0002 and grading will establish.
- Still next in the mission after this: workflows versus agents (when to use a fixed workflow vs. an agent), and multi-agent systems.
