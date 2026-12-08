---
status: active
---

# The model picks a tool from its description, with no memory of past sessions

On quiz 0001 q6, Riley correctly explained that the model picks which tool to call from the descriptions it is given - name and purpose, matched against the request - without ever seeing the tool's code. That part is solid. But Riley added, unprompted, that the model "remembers on its own" which tool it picked for similar questions in earlier sessions. There is no such automatic memory; every call starts fresh unless the program deliberately feeds in that history. This is the same misconception (M3) Riley correctly ruled out as a wrong answer on q1.

**Evidence:** quiz 0001, submission s1, item q6, graded partial with misconception M3.

**Implications:** A retake on q6 only needs to retest the memory claim, not the tool-selection mechanism, which Riley already has. This also flags M3 as not yet fully settled, since recognizing it as wrong in an MCQ (q1) didn't stop Riley from asserting it unprompted in a short answer (q6) - worth watching for again once memory and context are taught directly.
