# Misconception M3: thinks the model remembers past sessions automatically

On q6, Riley correctly explained the real mechanism of tool selection - the model matches a tool's name and description to the request - but added that it also "remembers on its own" which tool it picked for similar questions in earlier sessions. There is no such automatic memory: each call starts fresh unless the surrounding program explicitly carries something over.

**Evidence:** quiz 0001, submission s1, item q6 (partial: tool-matching idea correct, memory claim wrong).

**Implications:** The mission's next topic is context and memory, where this should be corrected early, since Riley currently believes something persists between sessions by default.
