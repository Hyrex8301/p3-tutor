# Review loop: lesson 0001 (context and memory, O3)

Two reviews ran (the maximum). The second reported `Findings: 0` in sections 1 (technical), 2 (pedagogy) and 3 (alignment); all seven of its remaining findings were in section 4 (overall quality).

## Review 1 (25 findings)

**Technical correctness (3 findings).** Dropped the overstated "only two things the model has to go on" in the warm-up. Fixed the "diminishing, and sometimes negative, returns" paraphrase to quote Anthropic's actual wording, "diminishing marginal returns." Redrew Figure 2's quality curve from rise-then-dip to a monotonic decline, matching Anthropic's claim that accuracy decreases as tokens increase, with title and caption updated to match.

**Pedagogy (6 findings).** Added a mix-up box to Section 1 (the model can see everything in the system) and Section 3 (the model itself remembers the previous step), since both sections had a misconception that bites without one. Defined "run" (Section 3), "session" (Section 4), "tool definitions" (Section 1's example, not only a quiz `data-why`), and "compaction" (a new aside in Section 2) in the visible teaching text, not only inside quiz feedback a learner might not click.

**Alignment with the learning goal (2 findings).** Rewrote Section 2's opening sentence to frame cost and context rot as one priced consequence of "what you put in the context window," tying it back to O3 instead of reading as a side cost lesson. Folded the "tool definitions" gloss into the body text (same fix as above) so the lesson doesn't lean on knowledge `NOTES.md` says the learner doesn't have yet.

**Overall quality (14 findings).** Broke up six three-paragraph runs (header mission box, and the s1/s2/s3/s5 example boxes) into paragraph+list+paragraph or merged-paragraph patterns. Added a sixth figure (a four-question decision checklist) to the practice section, which had none. Bolded the actual correction, not just the label, in all three existing mix-up boxes and the two new ones, and bolded the core claim (not just the term) in each summary bullet. Fixed two proofread issues: an awkward "cost quality" clause, and "a session days from now" reworded in two places.

## Review 2 (7 findings, all in section 4)

- Two opening paragraphs (Section 3, Section 4) ran four sentences in one `<p>`, over the three-sentence limit. **Fixed:** split each after its bold topic sentence.
- Section 5's example box ran three paragraphs in a row. **Fixed:** merged the first two into one three-sentence paragraph, leaving paragraph + paragraph.
- Section 1's example box used "tool definitions it can call," inconsistent with "tool definitions it can use" later in the lesson. **Fixed:** changed to "can use" throughout.
- Three more two-paragraph runs were flagged (Section 4's example box, the practice "Your turn" box, the closing footer). **Not changed:** `references/LESSONS.md` permits up to two consecutive paragraphs ("never run more than two paragraphs in a row"); each of these is exactly two, and the footer's two-paragraph shape matches the unmodified `lesson-template.html`. Treated as a false flag rather than a real violation.

No third review was run, per the two-review cap; the four remaining non-paragraph-run findings were fixed directly.
