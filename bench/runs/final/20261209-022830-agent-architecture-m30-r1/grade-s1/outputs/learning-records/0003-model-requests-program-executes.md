---
status: active
---

# Riley mixes up who runs the tool: the model or the program

On quiz 0001, Riley answered that the model itself opens the calendar (q2) and that running three tools plus writing the final answer is still one model call (q4). Both answers treat the model as if it executes the tool's code inside its own turn, rather than just outputting a request that the surrounding program then runs, with the result coming back as a fresh input. This is misconception M4.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both wrong, misconception M4).

**Implications:** This is the one gap flagged for a retake. The agent-loop record (0002) already states the loop correctly in the abstract; this shows Riley has not yet connected that abstract loop to the concrete fact that every step, including every tool call, is a separate model call ending in a request, not an execution.
