# Review record — lesson 0001 (context and memory, O3)

Two reviews ran, the maximum allowed. Review 2 still reported findings, so the loop stopped there (per the teach skill's "at most two reviews" rule) after applying fixes for every finding from both passes.

## Review 1 — 11 findings

**Section 1 (technical correctness)**
- Context rot tied only to "irrelevant or redundant material," when the source says recall degrades with token count generally. **Fixed:** reworded s3's opening and its check-yourself feedback to state recall degrades as tokens grow regardless of relevance, with irrelevance as a separate, additional cost.
- s6 contradicted itself on who performs retrieval ("the program... not the model" vs. "the model has to decide to make" the call). **Fixed:** reworded to "the program builds both on purpose... the model then decides, step by step, when to call each one."
- Compaction described as "summarizing or dropping," but the cited source only supports summarizing. **Fixed:** removed "or dropping"; compaction is now described purely as summarizing into a new window.
- Risk that "irrelevant = safe if relevant" reassurance could be read into the lesson. **Fixed:** same s3 rewording above addresses this.

**Section 2 (pedagogy)**
- Analogy sentences were fully bolded alongside the point sentence, breaking "bold the point, not everything." **Fixed:** un-bolded all six analogy sentences (s1–s6), keeping only each section's opening point in bold.

**Section 4 (overall quality)**
- Summary bullets were plain text except the closing line, so a skimmer reading only bold text would miss all five key ideas. **Fixed:** bolded the core clause of each of the five summary bullets.
- Two awkward sentences in s6 (stranded preposition; a misreadable "to a memory tool" clause). **Fixed:** both reworded.
- Length estimate (~3,500–3,600 visible words) was close to the low end of the safe range. **Fixed:** added a second check-yourself question to s2 (which also closed a plan/draft mismatch — the plan called for two checks per section, the draft had written only one) and expanded a few sentences.

## Review 2 — 9 findings (scoped to Sections 1, 2, 4 only, per the loop rule)

**Section 1**
- Figure 1's caption claimed chat views "never" show tool traffic — an unsourced absolute. **Fixed:** softened to "usually doesn't show," in the figure caption and in a matching check-yourself answer that used the same absolute wording.

**Section 2 (pedagogy)**
- Finding: each section's concrete example follows an abstract definition sentence, rather than leading with the example. **Rejected, not fixed:** `references/LESSONS.md`'s own prescribed section shape (line 44) is "state the point... explain... show a concrete example... then check" — explanation before example is the order the guide itself specifies, and the draft already follows it. Restructuring six sections to contradict the guide would not have been a correction.
- "Session" was used as a load-bearing term from its first appearance without a plain definition. **Fixed:** added a one-sentence definition of "session" at its first use, in s2.

**Section 4 (overall quality)**
- A four-sentence paragraph in s3 (point + context-rot definition + irrelevance point + cost point). **Fixed:** split the cost sentence into its own short paragraph.
- The "Your turn" practice prompt packed the setup, the given step, and the task into one dense paragraph. **Fixed:** split into a lead-in sentence, a "Given" list item, and a "Your part" question, avoiding three bare paragraphs in a row by using a list for the middle piece.
- Figure 1 was flagged as merely re-listing the same five labels already in the prose above it. **Fixed:** varied the five bars' widths to show typical relative sizes (message history and tool results largest), so the figure now shows a comparison the prose doesn't state in those terms.
- Misconception boxes bolded only the category labels ("Wrong idea:", "Fix:"), not the actual wrong idea or correction — a skimmer reading only bold text would see six empty labels. **Fixed:** bolded the quoted wrong idea and the core clause of the fix in all six mix-up boxes.
- "Loop" used ambiguously in s1 for both the harness gear loop and the agent loop in the same sentence. **Fixed:** disambiguated to "gear loop's contents" and "the agent loop runs."
- Figure 4 ("last 3 turns, kept intact") didn't match the worked prose example (30 steps, 20 compacted, implying 10 kept). **Fixed:** changed the prose to 23 steps / 20 compacted / 3 kept, matching the figure exactly.
- Length: review 2 reported "None" for the length check (holds within the 0.6–1.5x range), so no further change was needed beyond what review 1 already prompted.

## Not re-reviewed

Section 3 (alignment with the learning goal) had zero findings in review 1 and was explicitly excluded from review 2's scope, since nothing in it was touched between passes.
