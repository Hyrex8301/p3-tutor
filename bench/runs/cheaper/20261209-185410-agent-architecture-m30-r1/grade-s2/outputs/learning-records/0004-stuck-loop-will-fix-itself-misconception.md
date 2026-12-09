---
status: active
---

# Misconception: a stuck agent loop will fix itself given enough steps (M6)

Asked what best guards against an agent stuck making the same failing edit for 40 straight steps, Riley picked "no change, left to run longer it will eventually fix the bug" instead of a step limit.
This shows Riley does not yet see that a repeating failure is a sign the loop needs an external stopping condition, not more budget.

**Evidence:** Quiz 0001, submission s2, item q3 (wrong, misconception M6).

**Implications:** Retest this specific idea (stopping conditions / step limits as a safeguard, not just "the loop repeats until done") before teaching anything that assumes it, since it is a direct safeguard Riley will need to defend at the design review.
