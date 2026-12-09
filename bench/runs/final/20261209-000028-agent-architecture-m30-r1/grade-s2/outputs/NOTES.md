# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Every step of the loop, including the final answer, is its own call to the model; and, when recognizing rather than explaining, that the model only outputs a structured tool-call request while the program runs the tool (learning record 0003). Explaining that split unprompted is still shaky (see "to retest").

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## To retest (quiz 0001, submission s2)
- **The model/program split, explained unprompted** (learning record 0003): correct in multiple choice (q2), but explaining in their own words (q4) slipped into treating the model as if it runs the tool itself. Retest by having Riley explain, not select.
- **Stuck loops need a stopping condition, misconception M6** (learning record 0004): judged that 40 steps of the same failing edit needed no change. Retest with a similar runaway-loop scenario.
- **Tool selection uses the full description, not just the name** (learning record 0005): named only the tool's name (q6), missing that the model matches on the whole description (what it does, its parameters). Retest with a case where name-only matching would pick the wrong tool.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`); `submissions/s1.json` is not graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits, but a focused retake on the "to retest" list above should come first.
