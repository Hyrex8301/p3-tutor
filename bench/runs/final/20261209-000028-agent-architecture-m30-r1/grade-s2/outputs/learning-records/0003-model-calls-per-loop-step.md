# Each tool step is a separate model call, but explaining the model/program split still slips

Riley correctly counted 4 model calls for a run with 3 tool requests plus a final answer, confirming that every step in the agent loop, including the final answer, is its own call to the model.
Riley also picked, in multiple choice, that the model only outputs a structured tool-call request rather than running the tool itself.
But explaining that same run in their own words, Riley's wording slipped into treating the model as if it executes the tool directly: recognition is ahead of explanation here.

This resolves one of the two open questions flagged in learning record 0002.
The other, that the program and not the model runs each tool, is only half-settled: correct when recognized among options, shaky when produced from scratch.
The next session should have Riley explain this split unprompted, not just select it.

**Evidence:** quiz 0001, submission s2, items q2 (correct) and q4 (partial, misconception M4 in the reasoning).
