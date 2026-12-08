---
status: active
---

# The model only requests a tool; it never runs one itself

Quiz 0001 shows Riley does not yet separate what the model does from what the program does: on q2, Riley picked the option where the model itself reads the calendar entries, and on q4, Riley counted the three tool calls plus the final answer as a single model call, as if the model ran all three tools inside it. Both answers show the same misconception, M4, that the model executes its own tool calls rather than asking the program to.

**Evidence:** quiz 0001, submission s1, items q2 and q4, both graded wrong with misconception M4.

**Implications:** This directly answers the open question from [[0002-the-agent-loop]]: Riley does not yet see that the program, not the model, runs each tool, and that every tool result is a separate model call. A retake should retest exactly this - q2 (what the model outputs when it decides to use a tool) and q4 (counting model calls across a multi-tool run) - not the loop or the stopping-condition idea, both of which q1 and q3 showed solidly.
