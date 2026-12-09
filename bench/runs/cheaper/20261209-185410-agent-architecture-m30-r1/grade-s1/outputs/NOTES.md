# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- A step limit, not a bigger context window or a longer prompt, is the right safeguard against a stuck agent loop (learning record 0003).
- Can describe how a model picks a tool: it matches the tool's name and description to the request (learning record 0005), though see the memory mixup below.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Mixes up what a model outputs versus what the program does: thinks the model can run a tool itself and that several tool uses can happen in one model call (M4, learning record 0004).
- Thinks the model automatically remembers which tool it picked in earlier sessions (M3, learning record 0005); no such default memory exists.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): correct on q1 and q3, wrong on q2 and q4 (both M4), partial on q5 and q6 (q6 also M3).
  `s2` is not graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.

## To retest (from grading quiz 0001, s1)
- M4: that the model never runs a tool itself, and that each tool call (plus the final answer) is its own separate model call to count — quiz 0001 q2 and q4.
- Explaining *why* a tool's result is sent back to the model (not just that it is) — quiz 0001 q5.
- M3: that there is no automatic memory of earlier sessions; drop the "it remembers" claim when describing tool selection — quiz 0001 q6.
