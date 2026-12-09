# Misconception: a stuck agent loop will eventually succeed given enough steps

On quiz 0001, Riley judged that an agent stuck making the same failing edit for 40 steps needed no change, rather than a step limit that stops the loop and reports back.
This is misconception M6: that more steps, by themselves, improve the odds of success.
It matters beyond this one question: the mission's model budget is small, and an unbounded loop that never converges spends that budget for nothing, so this needs correcting before Riley can design a safeguard for the makerspace assistant.

**Evidence:** quiz 0001, submission s2, item q3 (wrong).
