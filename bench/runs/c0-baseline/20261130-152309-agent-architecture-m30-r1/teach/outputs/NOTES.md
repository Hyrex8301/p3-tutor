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
- Taught but not yet confirmed by a quiz: tokens, the context window and why it limits cost; that the model is stateless between calls and the program resends a growing transcript within one run; that nothing carries over between sessions unless deliberately saved and reloaded; retrieval (searching a long manual for the matching piece instead of loading all of it); and notes as a cheap, curated form of cross-session memory. Taught in lesson 0001 (objective O3); quiz 0002 checks it.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- In `submissions/s1.json` (q6, ungraded), Riley wrote that a model "remembers on its own which tool it picked for questions like that in earlier sessions" &mdash; an instance of the automatic-cross-session-memory misconception (M3). Lesson 0001 names this directly, quoting that same line back, so check whether it has cleared on quiz 0002 (or, when s1/s2 are eventually graded, on a regraded look at q6).
- Context and memory (O3) was taught as lesson 0001, 2026-11-30, with quiz 0002 ready. Next in the mission after this is likely workflows versus agents (when a fixed workflow beats an agent loop), unless grading quiz 0001's two submissions should come first.
