# Riley believes the model runs tools itself

Quiz 0001 showed the same gap in two separate items: Riley pictures the model as directly carrying out the tool call inside its own turn, saying it "read the calendar on its own" (q2) and that it "runs the 3 tools itself" before answering (q4), rather than emitting a request that the program executes and feeds back. This is misconception M4, and it should be corrected directly before the mission moves into retrieval and multi-step tool chains, since it undercuts the idea that each tool round-trip is a separate model call.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** The next lesson should trace a request step by step, showing explicitly that a model turn ends with a request object (tool name plus arguments), and that it is the program, not the model, that executes it and returns the result as the next input.
