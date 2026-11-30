# Open misconception: a loop will fix itself without a stopping condition (M6)

On a question about a coding agent stuck repeating the same failing edit for 40 steps, with all 40 still in context, Riley chose "no change needed, it will eventually fix the bug" over adding a step limit. This is M6: the belief that an agent loop needs no explicit stopping condition, that running longer is itself the fix.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, misconception M6).

**Implications:** Worth a direct hit when teaching stopping conditions, since an unbounded loop is also a budget risk under the mission's small model-budget constraint.
Also noticed in q4: phrasing ("it runs check_calendar... itself") brushed against M4, the model running the tool itself, even though q2 in the same submission answered that correctly. Likely a wording slip rather than a held belief, but worth a quick retrieval check before assuming it is resolved.
