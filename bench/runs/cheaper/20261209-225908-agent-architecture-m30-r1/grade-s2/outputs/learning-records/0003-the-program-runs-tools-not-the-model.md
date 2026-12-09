# The program runs each tool, and every step is a separate model call

Riley correctly answered that the model's output when it wants to use a tool is just a structured request naming the tool and its arguments (not the tool's code, and not the result), and separately that a three-tool run takes four model calls in total, one per tool request plus one for the final answer. This closes the open question from [[0002-the-agent-loop]]: Riley now sees that the program, not the model, executes each tool, and that every step of the loop is its own call to the model.

**Evidence:** Quiz 0001, submission s2, items q2 and q4 (graded correct, 2026-12-09).

**Implications:** Future sessions can build on this without re-teaching it. What is not yet solid is *how* the model picks which tool to call: q6 shows Riley thinks it matches on the tool's name alone, rather than reading its full description — see the "to retest" note in NOTES.md.
