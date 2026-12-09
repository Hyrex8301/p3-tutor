# Riley conflates tool selection with the model remembering past sessions

Riley correctly said the model picks a tool by matching the request against each tool's name and description, but added, unprompted, that the model "also remembers on its own which tool it picked for questions like that in earlier sessions" — treating cross-session memory as a built-in part of tool calling rather than a separate feature the program would have to add (misconception M3).

**Evidence:** quiz 0001, submission s1, item q6 (partial).

**Implications:** This matters directly for the mission: the makerspace assistant needs to remember each student's training status between visits, and Riley should see that this requires deliberate memory design, not something tool calling gives for free. Worth raising when context and memory is taught next.
