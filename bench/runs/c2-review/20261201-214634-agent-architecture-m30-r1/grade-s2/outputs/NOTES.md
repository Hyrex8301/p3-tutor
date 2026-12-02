# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Picks correctly, when given the options, that the model only emits a structured tool request and never runs the tool itself — but that slips in free-response explanation, where "runs" creeps back in (learning records 0004).
- Can explain, unprompted, why a tool's result goes back into the model's next input (learning record 0005).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Does not yet reliably pick tool choice by a tool's full description (name, purpose, parameters); leans on the name alone (learning record pending retest, quiz 0001 s2 q6).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is graded (`grades/0001-s2.json`): 3 correct (q1, q2, q5), 2 partial (q4 — M4, right call count but "model runs the tool" language; q6 — tool choice by name alone), 1 wrong (q3 — M6, believing a stuck loop will fix itself without a stopping condition).
  `submissions/s1.json` is still ungraded.
- To retest, from quiz 0001 s2: q3 (M6, stopping conditions), q4 (M4, model vs. program running a tool), q6 (choosing a tool from its full description, not just its name).
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
