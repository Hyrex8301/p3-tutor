# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Sees a step limit, not a bigger model or a sterner prompt, as the real safeguard against a loop stuck repeating the same failed step (learning record 0005, quiz 0001 q3).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions to retest
- **M4, model runs tools itself (not just requests them):** on quiz 0001, picked "the model reads the calendar itself" over "the model outputs a request naming the tool and arguments" (q2), and counted three tool calls plus a final answer as one model call instead of four (q4). Learning record 0003. Retest with a fresh scenario on both: what the model outputs when it calls a tool, and counting model calls across a multi-tool run.
- **M3, automatic memory between sessions:** on quiz 0001 q6, gave the right mechanism for tool selection (matching name/description to the request) but added, unprompted, that the model also remembers its own past tool choices across sessions. Learning record 0004. Retest just the memory claim, since the tool-selection half was already right.
- **q5, incomplete (no misconception, verdict partial):** said the tool result "sends it back to the model" but did not say why — that it becomes the model's next input so it can decide the next step or give the final answer. Retest just the "why," since the "what" was already right.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded in `grades/0001-s1.json`, and `submissions/s2.json` four days later, from memory, as spaced practice, not yet graded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. The M3 misconception above (assuming the model remembers on its own) is directly relevant there.
