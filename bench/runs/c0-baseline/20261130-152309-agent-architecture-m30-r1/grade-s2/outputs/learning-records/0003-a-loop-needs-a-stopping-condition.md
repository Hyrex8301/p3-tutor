# A loop still needs a way to stop

Riley knows the agent loop itself well (confirmed again on quiz 0001, q1, q2, q4, q5: picks actions, the program runs them, results come back), but on q3 chose "no change, it will eventually fix the bug" for an agent stuck repeating the same failing edit, instead of a step limit. This is M6: believing an agent will get there eventually, with no need for an explicit stopping condition. Worth confirming fixed before the design review, since the makerspace assistant will need this safeguard.

**Evidence:** quiz 0001, submission s2, item q3.
