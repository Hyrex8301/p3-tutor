# Review record: lesson 0001 (context and memory, objective O3)

Two review passes ran, both the maximum allowed.

## Review 1 — 14 findings

**Technical correctness**
- Context window definition omitted the model's own output. Fixed: reworded to "take in and give back," listing output as a component.
- Footer claimed a quiz was "ready" before one existed. Fixed: named the quiz (0002), written immediately after the lesson in this same session.
- "All of it billed" overclaimed what the Claude Platform Docs page says about billing. Fixed: reworded to "every token in that total is what you're charged for."
- "Nothing is dropped between steps" stated as an absolute, when the source frames full retention as default behavior with compaction as the primary counter-strategy. Fixed: added "by default" and a clause noting a program can be built to trim or summarize.

**Pedagogy**
- Mix-up boxes in s1 and s3 packed an extra "Example:" sentence onto the Fix line, breaking the three-short-lines rule. Fixed: removed the example sentences.
- "Session" used in s2's analogy before its formal definition in s3. Partially fixed in review 1 (dfn added in s3); review 2 caught two earlier uses (header lead, s1 analogy) still naming it undefined — see review 2.

**Overall quality**
- Header's lead paragraph and mission-box paragraph were separated only by a plain `.meta` info bar, not a qualifying break. Fixed: changed the bar from a `div`/`span` structure to a genuine `ul`/`li` list (added `list-style: none` to `.meta`).
- s2's recap paragraph just restated Figure 2's content. Fixed: replaced with a new point (step 3's call pays for every token sent in steps 1 and 2) instead of re-describing the figure.
- Mix-up boxes and the worked-example list only bolded labels, not substance — invisible to a bold-only skim. Fixed: bolded the key phrase in each Wrong idea / Fix line and each worked-example step.
- Summary bullets had no bold at all. Fixed: bolded the core term in each bullet.
- Comma splice in s2's climbing analogy. Fixed with a semicolon.
- Ambiguous "different sources, same destination until needed" in s5's Fix line. Fixed: reworded to "but both only get added to context when needed."

## Review 2 — 7 findings

- s1's video-game analogy said the inventory "is refilled fresh for each call," contradicting s2's point that nothing is dropped between steps. Fixed: reworded to describe crowding instead of refreshing, and avoided the word "session" (not yet defined at that point).
- s3's citation to Anthropic's article was stretched to cover a claim specifically about multi-day, separate user sessions, which the article doesn't address directly (it discusses resets within one long task). Fixed: reworded the claim to match the source's own framing (a reset, read back via notes) and added an aside generalizing to any gap length, crash included, without needing a session-specific citation.
- "Session" appeared, undefined, in the header's lead sentence and s1's analogy, before s3 defines it. Fixed: removed the word "session" from both earlier spots (header now says "once that conversation ends" / "once a brand new conversation starts"; s1's analogy no longer uses the term).
- Figure 6 was judged to mostly re-render the worked-example list step for step rather than adding new information. Judgment call: kept the figure and the list both, since LESSONS.md requires a step-by-step worked example in prose regardless of a diagram, and changed the figure's caption to carry a point the list doesn't state (the size contrast between Monday's growing calls and Thursday's small one, which is the visual case for note-taking) rather than reshaping the SVG itself.
- "A token is the small chunk of text a model counts in" read ambiguously. Fixed: reworded to "the unit of text a model counts by."
- The header's lead sentence stacked four clauses in one ~53-word sentence, dense for this learner's stated preference to read something once. Fixed: split into two sentences.
- Estimated word count (~3,000–3,200) sat near the bottom of the 30-minute budget. Addressed: added four `aside.note` elements (cost-per-token, session-independent-of-gap-length, retrieval-doesn't-guarantee-correctness, storage-can-be-plain) and two new check-yourself questions (s1, s3), each tied to the surrounding content rather than padding, bringing the lesson closer to its target length.

No third review was run, per the two-review cap; the review-2 fixes above were applied directly.
