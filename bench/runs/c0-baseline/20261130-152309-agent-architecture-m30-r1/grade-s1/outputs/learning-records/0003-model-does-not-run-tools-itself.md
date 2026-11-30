# Riley believes the model can run tools itself (M4), not just request them

Quiz 0001, submission s1, answered both q2 and q4 as if the model directly reads a tool's result (opening the booking system itself) or runs several tools inside one call, rather than only ever outputting a request that the program carries out between separate model calls.
This settles the open question from [[0002-the-agent-loop]]: Riley does not yet see that the program runs each tool and that every step is a separate model call.
A related slip on q6 (graded partial, M3) added that the model remembers its past tool choices across sessions on its own, which points at the same root gap - crediting the model with persistence and action it doesn't have on its own.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (M4), item q6 (M3).

**Implications:** Before teaching context and memory, revisit the laser-cutter trace from the agent-loop lesson and have Riley narrate, line by line, which output is the model's and which is the program's; memory only makes sense once it's clear nothing carries over by default.
