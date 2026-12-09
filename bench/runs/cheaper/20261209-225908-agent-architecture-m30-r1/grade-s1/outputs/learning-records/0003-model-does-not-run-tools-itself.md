# Riley believes the model runs tools and reads data directly

On quiz 0001, Riley chose "the model opened the booking system on its own" (q2) and said the model "runs the 3 tools itself" in one call (q4), rather than seeing that the model only outputs a structured request and the surrounding program executes it. This is the opposite of what record 0002 flagged as unchecked, and it is the most load-bearing gap for the mission: the makerspace assistant's architecture depends on where the model's turn ends and the program's begins.

**Evidence:** quiz 0001, submission s1, items q2 and q4, both graded wrong with misconception M4.

**Implications:** Teach the model/program boundary explicitly before going further into tools - each model call ends in one tool request or a final answer, never the tool's execution. Retest with items shaped like q2 and q4.
