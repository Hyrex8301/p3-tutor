# Believes a stuck agent loop will fix itself given enough time

Riley picked "no change, it will eventually fix the bug" for an agent stuck repeating the same failing edit for 40 steps, instead of adding a step limit. This is M6: treating persistence alone as a stopping mechanism, when a loop needs an explicit external check (a step limit, a changed strategy, a human) to end. Not yet corrected — the retake and the next lesson on agent architecture should land this before workflows-vs-agents, since "when does it stop" is central to that decision.

**Evidence:** quiz 0001, submission s2, item q3.
