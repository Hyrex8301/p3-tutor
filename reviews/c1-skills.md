# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c0-baseline/20261130-152309-agent-architecture-m30-r1

**My thoughts:**

There seemed to be some spelling or grammar errors or just hard to read, for example: "It rises, because every earlier message is resent along with the new one." I originally read it as present, like it was there which i suppose gives the same context but hard to follow. I also don't like reading that much. I want quick information, not an info dump that takes 30 minutes. I like the check-yourself questions with multiple-choice options, but make it more friendly for any user, not just technical ones, with tightly packed information. I want it to be more tightly compact instead of shorter, since the length check is fine.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts found the lesson hard to read, too much of an info dump, and liked the check-yourself questions, so the teach skill's lesson guide now asks for compact sections that open with their point, plain wording proofread for words that read two ways (such as "resent"), and two plain-language check-yourself questions per section, keeping the same word budget so the length check still passes.

### Round 2

**Run:** bench/runs/_live/20261130-233948-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

Lesson 3 · 30 minutes but should be lesson 2. the sections get to the point fairly quickly. i want to be able to skim and get information so bolding or highlighting the super key points is important. the check yourself is great and i like the new wording, it feels like anyone would be able to understand the questions. I do not like the open ended questions that have the reval answer button. after seeing more check yourselfes that are multiple choice i like those. However, i dont mind having a few open ended questions in there to get me thinking. usually the common mixups are super long and i dont want tp read that much text all at once. i think there should be more worked examples and even though the paragraphs are shorter its still paragraph after paragrah. I would like to see more graphs and diagrams instead of so many words.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/references/LESSONS.md
- Why: The thoughts want a lesson they can skim, without paragraph after paragraph or long mix-ups, and more diagrams instead of words, so the lesson guide now bolds each section's point and its key phrases, allows no more than two paragraphs in a row, asks for a figure in nearly every section (five or more in 30 minutes) in place of prose, and keeps every mix-up box to three short lines.

### Round 3

**Run:** bench/runs/_live/20261201-000506-agent-architecture-m30-r1, a run of teach, tutor-p01 and tutor-p02

**My thoughts:**

I really like the bold being at the top and having an overall idea at the very top of the page. I think that's pretty good. I also enjoy the diagrams. I think the page looks really clean, and it's also really easy to read. You can see that all of the check-yourself questions look good. The "Why this matters for you" part is important, as well as the common mix-ups. I don't see multiple paragraphs in a row anymore, so it mostly breaks it up. I'm able to actually read most of this and comprehend all of it. It's also pretty easy to skim, which I like, and I'm able to get all of this information. The summary at the end is also very nice.

As far as the tutor responses go, I think it responds very well to both of the questions that were asked. In the first one, we could maybe add some examples. I know it tries to use an analogy of a Catan setup, which is a decent example, but I think having actual examples of what I'm trying to practice could be a good thing to add, while also relating it to other things as well. So I think keeping it a little more concise and getting the point across would be nicer. You could also use diagrams or other things like that. But keeping it a little more concise, while not using any jargon or words that I may not know, could be helpful.

As far as the second question goes, which is asking the TA to check for answers, I think the tutor replies very well. I like that it doesn't give the answer and tries to walk you through the problem again, or maybe it could ask if you have any questions specifically about the problem. It doesn't just give you the answer or tell you if it's correct before you turn something in. I think that's important.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The thoughts want tutor replies that are more concise, free of jargon, built on a real example of what is being practiced plus an analogy or small diagram, and that keep refusing quiz answers while asking what part of the problem is unclear, so a tutor skill of its own now does the chat job with those rules and a stricter check that no hint, label or example settles an open quiz item.

### Round 4

**Run:** bench/runs/_live/20261201-044703-agent-architecture-m30-r1, quiz, tutor-p01 and tutor-p02

**My thoughts:**

I think the tutor skill definitely helped. I see that it doesn't give any information away, even if it's just a retake, but it will help walk you through stuff, which I think is good. I also like that it is shorter and more concise, as a lot of the concepts are just one or two sentences instead of full paragraphs, and that's the same for both Probe 1 and Probe 2.

As for the quiz questions, I do like the multiple-choice options, and I also like the key's explanations. I want to take the quiz, and if I get something wrong, it should just mark in its memory that it's wrong. Later you will be able to take it again, but you should have to retake the quiz.

Just add some more variety to the questions.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The thoughts like the multiple-choice items and the key's explanations, want a retake rather than a second try after seeing the key, and ask for more variety, so a quiz skill of its own now mixes mostly multiple-choice items with short-answer and, where the objective has a quantity, number items, writes a plain explanation for every answer, locks answers once a quiz is handed in, and writes retakes as new quizzes built from what the learner got wrong.

### Round 5

**Run:** bench/runs/_live/20261201-050550-agent-architecture-m30-r1, quiz and grade-s1

**My thoughts:**

I want to change the "use teach for every request" line in the tutor's CLAUDE.md, so that each of my own tries reaches the right skill.

I think the quizzes have a good variety of multiple-choice and short-answer questions. I think the answer key looks good; the user never sees it, so it can be as long as it needs to be to get the correct information across.

I think the grading is good, but it shouldn't be done by the teach skill. I think all the other stuff should have its own skill, as I mentioned earlier. I think the feedback could be a little shorter. Maybe we just keep it to one or two sentences, especially if they got it correct; I don't think they need much of an explanation. I think a longer explanation is fine if they got it wrong, and maybe explain why they got it wrong and the common traps they would fall into. Otherwise, I think it looks good there. I also like the partial credit on the short answer. And then maybe re-quiz them later, as it saves in the memory, because the learning record for the grader looks pretty good. Only the part that they got wrong in a partial-credit answer should be retested.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/teach/SKILL.md
- Why: The thoughts want grading out of the teach skill, one or two sentences of feedback for a right answer and a fuller explanation with the common trap for a wrong one, partial credit kept, and only the missed part retested, so a grade skill of its own now does that and records what to retest, and the routing line in tutor/CLAUDE.md (with the teach skill's description, which said the same) now sends each request to its own skill, so the learner's own tries reach the right one.

## Major review

**Run:** bench/runs/c1-skills/TODO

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

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
