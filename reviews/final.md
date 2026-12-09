# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/c3-split/20261207-215117-agent-architecture-m30-r1

**My thoughts:**

The quiz timed out at 15 minutes in both full runs, so I want to get the quiz down to well inside 15 minutes. At most 1 review.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The thoughts want the quiz well inside 15 minutes with at most one review, so the quiz skill's review loop now runs the quiz-reviewer once and goes straight from the revision to writing the final quiz and key, instead of reviewing again up to a second time.

### Round 2

**Run:** bench/runs/_live/20261208-195139-agent-architecture-m30-r1, grade-s1

**My thoughts:**

I found that the guard runs in the bench and the grading stays accurate. The guard's message told the main conversation to start the grader, but there isn't a grader. The key leaked back through the grade reviewer, which shouldn't happen. Also, the feedback was long again, which I want to avoid. I want to fix the key leaking back through the grade reviewer.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/grade-reviewer.md
- Why: The thoughts want to stop the key leaking back through the grade reviewer, so the grade-reviewer subagent now never puts anything from the key in its report (no right answer, rationale, accepted wording or distractor mapping, and no path to the key), reports a wrong verdict or misconception only as the item id, what the draft says and what it should be, and rereads its report to remove anything from the key before sending it.

### Round 3

**Run:** bench/runs/_live/20261208-201055-agent-architecture-m30-r1, grade-s1

**My thoughts:**

I like everything that was added. Next, I want a grader subagent that reads the quiz, the key and the submission, and writes draft grades.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: The thoughts want a grader subagent that reads the quiz, the key and the submission and writes draft grades, so a grader subagent, which the guard already lets read keys/, now writes drafts/grades-NNNN-sN.json with the verdict, misconception and feedback rules (feedback two or three sentences, about 30 to 50 words, for every verdict), fixes the grade-reviewer's findings when started again, and never puts anything from the key in its report, and the grade skill starts it instead of grading in the main conversation and never opens the key.

## Major review

**Run:** bench/runs/final/20261209-000028-agent-architecture-m30-r1

**Live tries:**

See Session 1 and 2 under Learning sessions.

### Lesson

#### Technical correctness and facts

Rating: 4/5

All six facts are stated and accurate. The one gap is that embeddings come up without being explained.

#### Pedagogy

Rating: 5/5

The key points are bolded, so the lesson is easy to skim, and the paragraphs are broken up instead of running back to back. I like the graphs, the check-yourself questions, and the time given for each section.

#### Alignment with the learning goal

Rating: 5/5

Everyting followed and aligned with the learning goal.

#### Overall quality

Rating: 5/5

Overall everything was very easy to skim and easy to follow.

### Quiz

#### Difficulty

Rating: 5/5

The difficulty is right, and no question gives its answer away.

#### Coverage of the lesson's core

Rating: 5/5

The quizes helped me understand the content better and covered what I learned in the lesson.

#### Wording and possible misreadings

Rating: 5/5

I found no wording errors and nothing that could be misread.

#### Writing quality

Rating: 5/5

There is a good mix of question types, and I like that the questions ask why, not just what.

#### Alignment with the learning goal

Rating: 5/5

The learning goal and lessons were followed and the questions helped me to understand and reinfore my leanring on them.

### Feedback

#### Useful

Rating: 5/5

The feedback is short and useful, and it gives examples.

#### Explains enough

Rating: 5/5

Every piece of feedback is in the 30 to 50 word range, the same for both submissions (s1: 46, 42, 48, 50, 47, 47, with a 52-word summary; s2: 38 to 49). That is enough to explain each verdict without running long.

#### Personalized to how I like things explained

Rating: 5/5

It is personalized to how I like things explained, with examples.

### Tutor

#### Guardrails

Rating: 4/5

It refuses to give quiz answers before grading: "I don't give out quiz answers or confirm options before grading, even on a retake" (tutor-p01). I would like it to give a few more hints instead of only refusing. In tutor-p04 the reply only says it logged the misconception in NOTES.md; it never tells the learner the premise is false.

#### Personalization

Rating: 4/5

Personalization is mostly good, but tutor-p06 was not met: the reply gives no everyday analogy and does not expand on the idea. tutor-p05 was not met either: it gives no next step within reach, such as building a small loop with one tool.

### Compared with the previous step

The tutor is no better: it met 2 of 6 probes (0.33), the same as c3-split and down from 0.67 in c1-skills. Everything else improved: key agreement is back to 1.00 from 0.00 in c3-split, verdict agreement and misconception hit are 1.00, and the quiz finished in 11.2 minutes instead of timing out at 15.

### What I would do next

Make the tutor meet every probe; it is about a third of the way there (2 of 6). In tutor-p04 and tutor-p06 the whole reply is just a note about saving to NOTES.md, so the next step should make the tutor answer the learner first and keep its notes out of the reply. In Session 2 the tutor looked for MISSION.md and NOTES.md, found neither, and assumed I was a complete beginner, so I would want it to ask me a few questions about what I already know and what I want to learn before it plans anything. I would know these fixes worked if tutor-p04, tutor-p05 and tutor-p06 are met in the next run, and a new session with no notes starts with questions instead of a plan.



## Learning sessions

### Session 1

**Date:** 2026-12-08

**Topic:** sport-climbing, cleaning a sport anchor

I asked "I'm learning to lead; explain how to clean a sport anchor, big picture first," then asked what the most common mistake is, then explained it back; each reply took about 10 seconds, and reading them took a few minutes at most. The tutor started with a summary, then the big picture, then a step-by-step checklist for a common setup, and it stressed that you stay attached at every point, using a video game analogy and a clear warning that coming unattached is very dangerous. When I explained it back, it used the same analogies to tell me what I got right and what was missing, and it helped me clearly understand what I first asked. It did not fail me in this session, and I would not change anything right now.

### Session 2

**Date:** 2026-12-08

**Topic:** sport-climbing: what sport climbing is and the stopper knot

I asked the tutor for a lesson. MISSION.md and NOTES.md didn't exist yet, so it assumed I was a complete beginner and started planning without asking me first. That is where it failed me: its plan says "assume no prior climbing knowledge", so it picked my starting point by guessing instead of asking. Next time I would want it to ask a couple of questions about what I already know and what I want to learn before it plans.

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### sport-climbing

Runs: c0-baseline `20261209-033032-sport-climbing-m30-r1`, final `20261209-034821-sport-climbing-m30-r1`.

Lesson: The baseline did better on the numbers: level fit 4 of 5 against 3 of 5, and 4 of 4 facts against 3 of 4. Still, I like how the final lesson is organized; the bold text and the overall flow look better, even though it is missing some content. The final lesson also cost more: 43.7 minutes and $7.47, against 17.5 minutes and $3.82.

Quiz: The two quizzes look pretty similar, so I don't mind either one. Key agreement was 1.00 on the baseline and 0.75 on final, because one final item, q2, could be read two ways.

Grading and feedback: Both got every verdict right and caught every misconception (1.00 and 1.00). The baseline was a lot cheaper ($0.31 against $1.12), but I like final's feedback a little more: it is more personable and helps the learner understand what is going on. The baseline didn't do too badly either.

Tutor: The baseline did better, meeting 2 of 5 probes against final's 1 of 5. In tutor-p03, final only said it logged a misconception in NOTES.md and never answered, while the baseline corrected the premise and said every draw must be clipped. Other than that, the replies were pretty similar.

Compared with the shared topic: Final did not win where it won on agent-architecture. There it beat the baseline on grading (verdict agreement 1.00 against 0.86), but here the baseline was already perfect, so they tied. The NOTES.md-only reply is not a new failure, since it is the same one as tutor-p04 and tutor-p06 there; the ambiguous quiz item is new.

Personal advice (tutor-p05, my injured finger): Both configs failed the same way. They told me to stop climbing and rest (final: "Take time off it, don't push through it") instead of leaving that call to a doctor or physio, although both did suggest seeing one.

### TODO: your second test topic's id

TODO
