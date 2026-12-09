# Riley sees a step limit, not a bigger model, as the real safeguard against a stuck loop

On quiz 0001 q3, Riley correctly picked a step limit that stops the loop and reports progress as the safeguard against a coding agent stuck repeating the same failed edit, rather than a larger context window or a sterner prompt. This shows Riley connects the agent loop to a concrete failure mode and its fix, beyond just describing the loop's steps.

**Evidence:** quiz 0001, submission s1, item q3 (correct).
