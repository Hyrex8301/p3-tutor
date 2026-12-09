# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- What the model itself outputs when it calls a tool (a request naming the tool and its arguments, not the tool's result or code), and that the program runs the tool and feeds the result back as the model's next input - solid when asked directly, but slips when folded into a compound question (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- What stops a stuck agent loop: currently treats "run it longer" as a fix rather than reaching for a step limit or similar safeguard (learning record 0004, misconception M6).
- How a model picks which tool to call when several exist: currently leans on the tool's name alone rather than its full description (name, purpose, parameters).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is graded (`grades/0001-s2.json`); `submissions/s1.json` is not yet graded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.

## To retest (from quiz 0001, submission s2)
- Stopping conditions for a stuck agent loop (M6) - q3, wrong. Retest with a different stuck-loop scenario.
- Model requests vs. executes a tool, under a compound question (M4) - q4, partial (the count was right, the reasoning slipped). Retest the same idea folded into another task, not asked standalone.
- Picking a tool by its full description, not just its name - q6, partial. Retest with a scenario where two tools have similar names but different purposes.
