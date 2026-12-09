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

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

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

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### TODO: your first test topic's id

TODO

### TODO: your second test topic's id

TODO
