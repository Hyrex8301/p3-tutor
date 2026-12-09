---
status: active
---

# Riley still thinks the model runs tools itself

Quiz 0001 answered the open question from [[0002-the-agent-loop]]: on q2, Riley picked "the calendar entries, which it read by opening the booking system on its own," and on q4 counted only 1 model call for a run with 3 tool calls plus a final answer, both showing the model is believed to execute the tool rather than just request it (misconception M4).

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both wrong, same misconception).

**Implications:** Next session should draw the line explicitly: the model only ever outputs a request naming a tool and its arguments; the surrounding program is what runs the tool and calls the model again with the result. A retake of q2- and q4-style items should follow once this is taught.
