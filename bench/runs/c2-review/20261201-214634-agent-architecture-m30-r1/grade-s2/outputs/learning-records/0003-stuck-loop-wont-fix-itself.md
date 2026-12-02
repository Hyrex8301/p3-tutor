# Riley assumes a stuck agent loop will resolve itself

On quiz 0001 (submission s2, item q3), facing an agent stuck repeating the same failing edit for 40 steps, Riley picked "left to run longer, it will eventually fix the bug" instead of a step limit.
This matters for the makerspace assistant directly: any tool-calling loop needs an explicit stopping condition, not faith that more steps resolve a stuck pattern.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, misconception M6).

**Implications:** M6 is open. Retest it before teaching workflow-vs-agent tradeoffs, since a safe stopping condition is part of arguing when a fixed workflow beats an open agent loop.
