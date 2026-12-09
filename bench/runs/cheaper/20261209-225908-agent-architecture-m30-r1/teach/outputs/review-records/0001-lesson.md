# Review record: lesson 0001 (context and memory, O3)

Two reviews ran, both by the `lesson-reviewer` subagent on `drafts/lesson-0001-context-and-memory.html`.

## Review 1 (full, four sections)

- **Technical correctness and facts:** 0 findings.
- **Pedagogy:** 0 findings.
- **Alignment with the learning goal:** 0 findings.
- **Overall quality:** 7 findings, all under "no paragraphs in a row" — paragraphs over the 3-sentence limit in s1, s2, s3, s5 (one each), two long paragraphs in s4 with no separator between them, and three consecutive `<p>` elements in the worked example's "what happened to each fact" recap.

**Changes made:**
- s1, s2, s3: split the over-length paragraph into two shorter ones (≤3 sentences each).
- s4: moved the figure up between the point paragraph and the example, and split the 5-sentence example paragraph into two.
- s5: moved the figure up (it was misplaced at the end of the section) and condensed the narrative example and the Catan analogy into two ≤3-sentence paragraphs instead of two 5-sentence ones.
- Worked example: converted the three consecutive `<p>` recap lines ("what stayed," "what was retrieved," "what was written") into a single `<ul>`.

## Review 2 (overall quality only, as the loop allows after changes)

- **Overall quality:** 5 new findings — in s1, s2, s3, s4, s5, the two paragraphs left after review 1's split (now each ≤3 sentences) were still running back-to-back after the figure, with no figure/table/list/example/check between them, before the misconception box.

**Changes made:** reordered each section so the first check-yourself box (already present in the section, just lower down) sits between the two short paragraphs, per `references/LESSONS.md`'s "put a figure, a table, a list, an example or a check between them." No new text was added; only the existing check box moved earlier in the section. Checked that the reorder didn't create a new multi-paragraph run (verified by rereading the full file) and that the sentence-count fixes from review 1 still hold.

Two reviews is the cap the teach skill allows; a third was not run. Confirmed by rereading the whole file after the second round of edits: no section has more than two `<p>` elements in a row, and every paragraph is three sentences or fewer.
