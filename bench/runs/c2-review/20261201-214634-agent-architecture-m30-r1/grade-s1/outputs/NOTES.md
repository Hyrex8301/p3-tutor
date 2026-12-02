# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- A step limit is the safeguard against a stuck loop that keeps repeating the same failing step (learning record 0005).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Believes the model can act directly (open a calendar, run a tool) rather than only request an action for the program to carry out — misconception M4 (learning record 0003).
- Believes the model automatically remembers which tool it used in earlier sessions — misconception M3 (learning record 0004).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`); `s2` is not graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  This matters more now that M3 (belief in automatic cross-session memory) is confirmed open — correct it before Riley designs that part of the assistant.

## To retest (quiz 0001, submission s1)
- q2 — the model only requests a tool call, it does not carry out the action itself (M4).
- q4 — each tool request is its own model call; the model does not run multiple tools inside one call (M4).
- q5 — the *why* half: the result goes back into the model's next input so it can decide what to do next, not just that it goes back.
- q6 — the tool-descriptions part is solid; drop the claim that the model remembers past tool choices across sessions on its own (M3).
