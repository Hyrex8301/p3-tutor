# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Misconception M4 (believes the model can run a tool itself, or run several tools inside one call, rather than only requesting an action for the program to carry out): shown on quiz 0001 s1, q2 and q4 (learning record 0003). Not yet corrected.
- Misconception M3 (believes the model remembers things across calls or sessions on its own): a slip on quiz 0001 s1, q6, added to an otherwise correct answer. Not yet corrected.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded (`grades/0001-s1.json`), and `submissions/s2.json` four days later from memory, as spaced practice, not yet graded.
  s1: correct on q1 and q3 (agent loop structure, stopping conditions); wrong on q2 and q4 (M4); partial on q5 (missing the "why" half) and q6 (M3 slip added to an otherwise correct answer).
- Next in the mission is context and memory, but first revisit the agent-loop trace to fix M4 and M3 - memory only makes sense once Riley sees that nothing carries over between calls by default.
