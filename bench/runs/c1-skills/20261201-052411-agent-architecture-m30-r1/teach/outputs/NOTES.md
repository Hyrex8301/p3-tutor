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
- Taught but not yet confirmed by a graded quiz: tokens and the context window as a shared, billed budget; that nothing persists between sessions by default; retrieval (searching a document for the matching chunk) and notes (short facts written and read back) as the two forms of memory (lesson 0001, quiz 0002).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- In `submissions/s1.json` q6, Riley's otherwise-correct answer added, unprompted: the assistant "also remembers on its own which tool it picked for questions like that in earlier sessions." That is M3 (automatic memory of every earlier conversation) showing up before it was ever taught. Lesson 0001 targets M3 directly (the "between sessions" section and its mix-up box); worth checking quiz 0002 q1 and q4 for whether it has cleared.
- Lesson 0001 (`lessons/0001-context-and-memory-in-an-agent.html`, O3, 30 min) taught the context window, what carries forward within a run versus between sessions, and retrieval and notes as the two forms of memory. Quiz 0002 and its key are ready; a cheat sheet (`cheatsheets/0001-context-vs-memory.html`) covers the glossary and the three-question decision routine.
- Next in the mission, once O3 is checked: workflows versus agents (when the assistant should just be a fixed script).
