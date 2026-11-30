# Riley assumes the model remembers past sessions on its own

On quiz 0001 (submission s1), q6, Riley correctly described tool descriptions but added, unprompted, that the model "also remembers on its own which tool it picked for questions like that in earlier sessions." This is the same automatic-memory misconception named M3 in quiz 0001's key (q1, option b) — the assistant does not retain anything between sessions unless the program explicitly saves and reloads it.

**Evidence:** quiz 0001, submission s1, item q6.

**Implications:** This lands right where the mission goes next ([[0002-the-agent-loop]] already flagged context and memory as the next topic, and [[mission-agent-architecture]] needs this for the makerspace assistant to remember a student's training status between visits). The upcoming lesson should open by correcting this directly: nothing persists across sessions unless the program writes it somewhere and reads it back in.
