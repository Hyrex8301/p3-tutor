# A step limit is the safeguard against a stuck agent loop

Riley correctly identified that an agent repeating the same failing edit for 40 steps, with all of it still in context, needs a step limit that stops the loop and reports back — and explicitly rejected a bigger context window and a sterner prompt as non-fixes, since neither addresses why the loop is stuck.

**Evidence:** quiz 0001, submission s1, item q3, graded correct.

**Implications:** Riley now has a concrete answer to "when does an agent stop," which the mission needs for arguing design choices at review; this can be built on directly when the mission reaches workflows-versus-agents and cost control.
