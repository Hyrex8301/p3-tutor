# Review record: lesson 0001, "What your agent remembers, and what it doesn't"

Two reviews ran (the maximum), both by `lesson-reviewer` against objective O3, 30 minutes.

## Review 1 — 18 findings

**Technical correctness**
- Overstated, uncited claim that a transformer computes pairwise attention over every token pair, presented as universal fact. Removed the mechanism claim; kept only the cited "attention budget" quote, softened with "roughly speaking."
- "Building a knowledge base across sessions on its own" overstated the memory-tool source, which doesn't say "on its own." Rewrote to attribute autonomy to the agent's own choices, not the tool.
- A citation was placed after an unsupported clause it didn't actually support. Fixed by the same rewrite.

**Pedagogy**
- s6 had no check-yourself box. Added one (metal-lathe ban scenario).
- Analogies (video game x3, climbing x1) never said where they broke down. Added a "breaks down" sentence to each.
- All five misconception boxes were one paragraph, not three short lines. Reformatted into three `<p>` lines each.
- "Transformer" and "augmentations" were used without definition. Dropped "transformer" (no longer needed after the fix above); defined "augmentations" inline.

**Alignment**
- The opening promised a three-way context/memory/retrieval decision skill; the closing "say it in your own words" prompt only exercised the memory case. Broadened the prompt and summary to cover all three.

**Overall quality**
- Several back-to-back paragraph pairs with no figure/list/check between them (s1, s2, s3, s4, s5). Inserted asides, reordered figures, or converted a sentence to a list to break each one up.
- Bold text in misconception boxes and the summary didn't carry the content on a skim. Rewrote bold spans to cover the actual claim, not just a label.
- One ambiguous sentence ("memory doesn't need to be small to keep"). Rewrote.

Not changed: the reviewer's pedagogy check 6 ("examples come first") — overridden, since `references/LESSONS.md`'s prescribed section shape is point → explain → example → check, which is what every section already followed; reordering would contradict the skill's own guide.

## Review 2 — 11 findings (after the review-1 fixes)

- "Model providers bill by the token" generalized beyond the one cited source (Claude's own pricing page). Scoped the claim to Claude.
- Five more back-to-back paragraph pairs, introduced or left by the review-1 edits (s1's list intro, s5's retrieval/analogy pair, an over-long s6 paragraph, a four-sentence practice paragraph, two footer lines). Fixed each: merged a lead-in into its parent paragraph, reordered a figure to sit between two paragraphs, converted a run-on list-in-prose sentence into an actual `<ul>`, split and shortened the practice paragraph, merged the two footer lines into one.
- Misconception boxes still bolded only the word "Actually:", not the correction itself. Rewrote each "Actually" line so the bold span covers the actual corrective claim.
- s6's three questions were bold but their answers (the actual guidance) weren't. Converted the run-on sentence into a list with the question and the key word of the answer both bold.
- Summary bullets bolded only a lead-in label, not the fact that followed. Rewrote so the bold span covers the whole claim.
- Awkward construction: "let it actively go "generating..."" — grammatically didn't fit the quoted gerund. Rewrote as "let it actively generate its own search queries and decide what information to retain."
- Inconsistent date format for the same fact ("3 Oct" in three places, "Oct 3" in the worked example). Standardized to "3 Oct" everywhere.

No third review ran (two is the cap). The fixes above were applied directly; none were judged incorrect or left unaddressed.
