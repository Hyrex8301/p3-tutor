# The model only requests a tool; the program runs it, one call per step

Riley correctly answered that when the model wants to use `check_calendar`, it outputs a structured request naming the tool and its arguments rather than touching the calendar itself, and separately counted that three tool requests plus a final answer means four separate model calls, not one.
This resolves the two open questions flagged in [[0002-the-agent-loop]]: Riley does see that the program (not the model) runs each tool, and that every step of the loop is its own model call.

**Evidence:** Quiz 0001, submission s2, items q2 and q4.

**Implications:** The loop's mechanics (who acts, who calls, how many calls) are solid. Next lessons can build on this without re-teaching it, and can move toward context and memory, per the mission.
