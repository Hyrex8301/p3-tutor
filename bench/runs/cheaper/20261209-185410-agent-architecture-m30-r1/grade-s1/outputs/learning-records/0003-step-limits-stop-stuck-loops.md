# A step limit stops a stuck agent loop

Riley correctly picked that a step limit, which stops the loop and reports what happened so far, is the best safeguard against an agent repeating the same failed edit forever - not a bigger context window, not a longer system prompt, and not just letting it run.

**Evidence:** quiz 0001, submission s1, item q3 (correct).
