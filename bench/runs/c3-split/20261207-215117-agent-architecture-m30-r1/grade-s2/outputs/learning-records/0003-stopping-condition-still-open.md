# A stuck loop needs a step limit, not more tries

Asked what best guards against a coding agent stuck repeating the same failing edit for 40 steps, Riley picked "no change, it will eventually fix the bug" rather than a step limit, showing M6: the belief that enough tries alone will get an agent there, even when nothing in its input is changing between steps.

**Evidence:** quiz 0001, submission s2, item q3 (wrong).

**Implications:** This is distinct from the loop mechanics themselves, which this same submission got right (q1, q2). A retake should test only the stopping-condition point.
