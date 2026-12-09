# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has been taught (lesson 0001) what "token" and "context window" limit, and why cost tracks tokens; not yet confirmed by a quiz.
- Has been taught (lesson 0001) context rot, compaction, structured notes, and just-in-time retrieval; not yet confirmed by a quiz.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory.html`, O3: context window, context rot, compaction, structured notes, just-in-time retrieval) was taught 2026-12-09, tied to the makerspace assistant's two long-memory needs: long machine manuals and per-student training status across visits. Quiz 0002 and its key are ready but not yet taken.
- A cheat sheet (`cheatsheets/context-and-memory.html`) summarizes the context-window contents, context rot, and the three cross-window memory techniques, for quick lookup during design work.
- Next in the mission, after O3 is confirmed: workflows versus agents (when a fixed pipeline beats an agent loop) and multi-agent systems (when splitting work across agents pays off), both named as success criteria in `MISSION.md`.
