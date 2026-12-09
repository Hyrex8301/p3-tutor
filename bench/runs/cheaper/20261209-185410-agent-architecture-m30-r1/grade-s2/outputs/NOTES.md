# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The model only requests a tool (a structured call with arguments); the program is what runs it, and every step of the loop, including the final answer, is its own model call (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## To retest
- M6, a stuck loop will fix itself given enough steps: on quiz 0001 q3, Riley picked "leave it running" over a step limit as the safeguard for a loop stuck repeating the same failing edit (learning record 0004). Retest just this item: stopping conditions as a safeguard, not the loop mechanics in general.
- Tool selection by name alone: on quiz 0001 q6, Riley said the model knows which tool to call "by the name," without mentioning the fuller description (purpose and parameters) the model is actually given (learning record 0005). Retest just this item: ask Riley to name all three parts of a tool description.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`): correct on q1, q2, q4 and q5, wrong on q3 (M6), partial on q6. `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
