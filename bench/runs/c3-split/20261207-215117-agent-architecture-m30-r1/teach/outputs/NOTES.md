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
- Not yet checked: whether lesson 0001 (context and memory) actually fixed the belief that a model remembers across sessions on its own (see below) — no quiz on it has been taken yet.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Taught lesson 0001 (`lessons/0001-context-and-memory.html`), objective O3: the context window (what counts toward it), what accumulates within a session versus across sessions, context rot and compaction, and deliberate memory via structured notes and just-in-time retrieval.
  Submission `s1.json`, q6, showed Riley believes a model "remembers on its own which tool it picked... in earlier sessions" — the lesson's section 5 was built directly around correcting this, quoting it back to Riley. Quiz `quizzes/0002.json` (key in `keys/0002.json`) checks whether it stuck, including a fresh scenario (q4) testing the same misconception.
- Next in the mission, after O3 is checked: workflows versus agents (when a fixed sequence beats an agent loop) — the mission's "argue which parts should be a fixed workflow" success criterion.
