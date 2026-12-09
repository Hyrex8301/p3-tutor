# A step limit, not a bigger model or longer prompt, stops a runaway loop

Riley correctly reasoned that a coding agent stuck repeating the same failing edit for 40 steps needs a step limit that stops the loop and reports what happened so far, not a larger context window or a more forceful prompt, since the agent already has all the context it needs and is still failing.

**Evidence:** quiz 0001, submission s1, item q3 (correct).

**Implications:** This is a concrete, usable safeguard Riley can cite when arguing for agent-program design choices at the makerspace team's design review, directly serving the mission's goal of defending an architecture.
