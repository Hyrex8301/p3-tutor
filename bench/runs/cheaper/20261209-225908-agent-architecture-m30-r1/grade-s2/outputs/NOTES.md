# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The program, not the model, runs each tool, and every step of the loop is a separate model call: confirmed on quiz 0001, submission s2, q2 and q4 (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Thinks a stuck agent loop (same failing edit, repeating) will eventually fix itself given enough steps, rather than needing an explicit step limit as a safeguard (misconception M6; quiz 0001 s2, q3).
- Thinks the model picks which tool to call by matching the tool's name alone, rather than by reading its full description (quiz 0001 s2, q6, partial).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` was graded 2026-12-09 (`grades/0001-s2.json`): correct on q1, q2, q4, q5; wrong on q3 (M6); partial on q6.
  `s1` has still not been graded.
- To retest, from s2: M6, why agents need an explicit stop condition rather than running until they happen to succeed (q3); that the model matches a tool's full description, not just its name (q6).
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
