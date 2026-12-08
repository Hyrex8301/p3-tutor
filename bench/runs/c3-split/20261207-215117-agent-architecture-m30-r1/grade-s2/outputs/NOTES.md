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

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is graded (`grades/0001-s2.json`); `s1.json` is still ungraded.
- s2 result: q1, q2, q5 correct - the loop itself, the model-outputs-a-request idea, and why a tool result goes back as the next input are solid.
  q3, q4 and q6 need a retake (see to-retest list below).
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.

## To retest (from quiz 0001, submission s2)
- **q3 - stopping a stuck loop:** picked "it'll eventually work" over a step limit. Misconception M6. See [[0003-stopping-condition-still-open]].
- **q4 - model requests vs. runs tools:** got the count right (4) but described the model as running each tool itself. Misconception M4. See [[0004-model-requests-vs-runs-still-shaky]].
- **q6 - how the model picks a tool:** said "by the name" only; needs the full description (name, purpose, parameters). See [[0005-tool-selection-by-name-only]].
