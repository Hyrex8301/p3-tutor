# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Correctly counts each step of the loop as a separate model call (3 tool requests + 1 final answer = 4 calls), an improvement over four days earlier; wording still sometimes says the model "runs" a tool where it means "requests" (learning record 0004).
- Knows the result of a tool call goes back into the model's next input so it can decide what to do next (quiz 0001, s2, q5).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Thinks a stuck agent loop will eventually fix itself given enough steps, rather than needing an explicit stopping condition (M6, learning record 0003) — not yet corrected.
- Picks a tool by name recognition alone, without weighting the rest of its description (quiz 0001, s2, q6: partial) — not yet corrected.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` is now graded (`grades/0001-s2.json`); `s1` is still ungraded.
- To retest (from grading `s2`): q3 — stopping conditions, M6, agent loop will not fix itself by running longer; q6 — tool selection needs the full description, not just the name (partial credit).
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
