# Riley believes the model can act directly, not just request an action

On quiz 0001, Riley twice treated the model as if it reaches into the world and does the action itself — picking the wrong option for how the model signals a calendar lookup (q2), and answering "1" for a run with three tool calls, as if the model ran all three tools inside a single call (q4). This is misconception M4: the model only ever outputs a request naming a tool and its arguments; the program is what actually runs it and calls the model again with the result.

**Evidence:** quiz 0001, submission s1, items q2 and q4, both graded wrong with misconception M4.

**Implications:** This was the open question left by learning record [[0002-the-agent-loop]] ("whether Riley sees that the program, not the model, runs each tool"). The answer is no, not yet — this is the priority to re-teach and retest before moving on to context and memory, since tool calling only makes sense once the model-requests/program-runs split is solid.
