# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261201-052411-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

I want the reviewer to go over the quiz first, as I find that to be very important. The reviewer should check for making more complex answers for multiple-choice options. Therefore, I really have to know the answer instead of eliminating the ones I know it's not.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: The thoughts want the quiz reviewed first, with multiple-choice options that cannot be ruled out without knowing the answer, so a quiz-reviewer subagent now takes each draft quiz before seeing the key, flags every option it could eliminate without knowing the idea first, along with the c1-skills review's q1 run-on stem and q2 single quotes, and the quiz skill drafts in drafts/, runs at most two review passes, and records them in review-records/.

### Round 2

**Run:** bench/runs/_live/20261201-205548-agent-architecture-m30-r1, a run of quiz and grade-s1

**My thoughts:**

The reviewer was very helpful and caught many trivial answers, as its record shows:

"q1-a, q1-c, q3-a, q3-b, q4-b, q4-c, q2-d: distractors were trivially eliminated, either by contradicting the stem's own premise or by absolute wording ("never", "always", "whenever")."

The grade reviewer should make sure that the feedback is shorter and the same length for all types of answers. I would also like to see some preferences in the feedback portion to help reinforce learning.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: The thoughts want a grade reviewer that keeps feedback short and the same length for every kind of answer and that brings in the learner's preferences to reinforce learning, so a grade-reviewer subagent now checks draft grades for length (two or three sentences, about 30 to 50 words, for every verdict), usefulness, explanation, personalization from PREFERENCES.md and verdicts, and the grade skill drafts in drafts/, runs at most two review passes and records them in review-records/; the skill's own length rule, which still asked for three to five sentences on a wrong answer, now asks for the same two or three sentences, so it does not fight the reviewer.

### Round 3

**Run:** bench/runs/_live/20261201-212419-agent-architecture-m30-r1, a run of grade-s1

**My thoughts:**

This is good, as the record shows:

"q2, q4, q5, q6 each ran 60-90 words across 3 sentences, far longer than q1/q3's ~40 words. Fixed: cut the restated-mechanism closing sentence from q2, q4, q5, q6; folded the Catan analogy into q4's main sentence."

Review 1 was able to see that q4 had a Catan analogy, so it used my preferences. Review 2 was able to find some longer summaries again in q2 and q4 and was able to shorten them. I see that the summary went down in words, which is what I was looking for. This makes it easier to follow and understand, building up the information.

I want the lesson reviewer to check that multiple paragraphs don't follow one another and that they are not too long. I want many diagrams over words, making it easy to skim. I also want it to check that all important information is bold, so when skimming I could understand all the information just from the bold text.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts want a lesson reviewer that checks for paragraphs in a row and long paragraphs, for diagrams over words, and that the bold text alone carries the lesson, so a lesson-reviewer subagent now reviews each draft lesson in four separate sections (technical correctness and facts with web-checked sources, pedagogy, alignment with the learning goal, and overall quality, which holds those three checks), and the teach skill drafts the lesson in drafts/, runs at most two review passes (the second only on sections with findings), writes lessons/ once and records the loop in review-records/.

## Major review

**Run:** bench/runs/c2-review/TODO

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
