# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261201-214634-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

The c2-review lesson was able to get a lot of my personality and preferences into the feedback, which I also liked a lot. I also enjoyed getting everything bold in the lessons, and I liked how the quiz questions were a little bit more difficult.

Some things the first draft had that should be fixed in the first draft: s6 had no check-yourself box, some claims were overstated, a citation came after a clause it didn't support, and there were back-to-back paragraphs. It took two reviews, the maximum, to fix them.

The first thing we should start fixing is the lesson plan, so the planner should make sure that every section gets a check-yourself box. The first one that should come is a planner.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts want the first draft fixed at the plan, starting with a planner that makes sure every section gets a check-yourself box, so a lesson-planner subagent now writes drafts/plan-NNNN.md before any writing, giving every section its bold point, word budget, key claim with its source, example, figure, at least one check-yourself question and a block order with no two paragraphs in a row, and the teach skill drafts the lesson from that plan section by section before its c2-review lesson review loop.

### Round 2

**Run:** bench/runs/_live/20261202-205045-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

I can see that the reviewer is still flagging things, which is good. It was able to reformat every mix-up box as a three-item list, which is nice. The overall quality also got fixed with a few findings.

The planner's plan also looks pretty good. It has the minutes requested and the total word budget, and I like the one win. I also like how there is an opening and warm-up to get the person used to actually reading the lesson and understanding what is coming next. I like that it is split into sections, so the lesson plan knows exactly what to write and in what order, and nothing ends up missing. I also like how each section has approximately how many words and how many minutes it will take, so the lesson will always be around the same size and take around the same time, regardless of what is in it.

Overall, I think that the lesson looks good.
The back-to-back paragraphs bother me the most. The plan already said no two paragraphs in a row, but the first draft still had them in all five sections, and it took both reviews to fix them. The next one that should come is a writer, which writes the draft from the plan section by section and follows its block order, so the first draft doesn't have back-to-back paragraphs.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts want a writer that drafts the lesson from the plan section by section and follows its block order, so the first draft has no back-to-back paragraphs, so a lesson-writer subagent now writes drafts/lesson-NNNN-<slug>.html one section per edit in the plan's block order, with a rule that no two paragraphs ever follow one another (stricter than LESSONS.md's "never more than two"), checks each section's block order before the next, and reports it per section, and the teach skill hands the drafting to it instead of writing the draft itself.

## Major review

**Run:** bench/runs/c3-split/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
