# Riley still thinks the model runs the tool itself

Quiz 0001 (submission s1) answers the open question from [[0002-the-agent-loop]]: Riley does not yet see that the program, not the model, runs each tool. On q2, Riley picked the option where the model "reads the calendar entries...by opening the booking system on its own", and on q4 wrote that the model "runs the 3 tools itself" in one call, undercounting the model calls (1 instead of 4). This is misconception M4, shown twice, not yet corrected.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Before moving on to context and memory, this needs a direct correction: the model only ever outputs a request naming a tool and its arguments; the program runs the tool and calls the model again with the result. Each such round trip is a separate model call.
