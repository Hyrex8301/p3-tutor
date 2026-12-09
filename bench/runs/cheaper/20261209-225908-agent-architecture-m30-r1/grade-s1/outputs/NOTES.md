# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Picks a step limit over a bigger context window or a sterner prompt as the safeguard for a loop stuck repeating itself (learning record 0005).
- Knows the model picks a tool from its name and description, not from its code (quiz 0001 q6, partial).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Thinks the model runs tools and reads data itself, rather than just requesting them for the program to run (learning record 0003).
- Thinks the model automatically remembers earlier sessions on its own (learning record 0004).

## To retest (from quiz 0001, submission s1)
- q2/q4 pattern - the model never executes a tool itself; it only outputs one tool request or a final answer per call. (M4, wrong on both)
- q6's memory claim only - the model has no automatic memory across sessions; tool selection from descriptions is already solid. (M3, partial)
- q5's "why" - that a tool result goes back into the model's next input so it can decide the next step, not just "it goes back." (partial, no misconception named)

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded in `grades/0001-s1.json`, and `submissions/s2.json` four days later, from memory, as spaced practice - not yet graded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits; the memory misconception above (M3) is the natural lead-in.
