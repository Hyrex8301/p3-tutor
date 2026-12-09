---
status: active
---

# A stuck agent needs a stopping condition, not more time

On quiz 0001 (submission s2), Riley picked "no change, left to run longer it will eventually fix the bug" for an agent stuck repeating the same failing edit for 40 steps. This shows misconception M6: treating a stuck loop as something that resolves on its own, rather than something that needs an explicit safeguard such as a step limit. This is new territory - [[0002-the-agent-loop]] covers the loop itself but not what stops it, and this is the first evidence either way.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, misconception M6).

**Implications:** A retake should present a different stuck-loop scenario (not the same 40-step bug) and check whether Riley reaches for a step limit or similar safeguard rather than "run it longer."
