---
name: grade
description: Grade the learner's answers to a quiz - a verdict on every item with partial credit where part is right, the misconception it shows, short feedback when it is right and a fuller explanation of the mistake and its trap when it is wrong - then record what to retest. Use it whenever the learner hands in a quiz, or asks for a submission to be graded or marked.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz and give them feedback that helps them learn.
Do the job in this conversation, in one pass, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner has just handed in a quiz in the chat, write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, and grade that.

## Read first

The current directory is the learner's workspace, and every path below is relative to it.
Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the quiz, its key, the submission, and the lesson on the quiz's objective if there is one.
Use Read, Glob and Grep to look around and Write to create files; no part of this job needs the shell.

## Verdicts

Judge what each response means, not how it is worded.

- `correct` when it means what the key's answer means, even if oddly worded, misspelled, or reached by a valid route the key did not expect; the key's `accepted` list gives examples of correct wordings, not the only ones.
- `partial` when part of it is right: one half of a two-part idea, the right method with a slip or the wrong unit, or the right answer with a stated reason that is wrong.
- `wrong` when it misses the idea, contradicts it, or is blank.
- For `mcq`, compare the chosen option with the key; if they wrote out an option's text instead of its id, match it to its option.
- For `numeric`, the number is right when it is within the key's tolerance (1% of the answer when the key gives none), after converting any unit the learner stated.
- If you are sure the key itself is wrong, grade against what is actually correct, and say so in the summary.

## Misconceptions

- Name a misconception id when the response shows one: for `mcq`, the key's `distractors` entry for the chosen option; for other items, the misconception the answer or its reasoning shows, from the ids the workspace already uses (the keys' distractors and rationales, `NOTES.md`, the learning records).
- Use `null` for a correct response, a slip, a blank, or a wrong answer that shows no known misconception, and never invent an id.

## Feedback

Write each item's feedback to the learner, in plain words and the tone `PREFERENCES.md` asks for.
Keep every item's feedback short and about the same length, two or three sentences, whatever the verdict: the learner builds understanding over several retakes, not from one long explanation.

- **Correct:** say it is right and give the one point that makes it stick.
- **Partial:** what was right, then exactly which part was off and why.
- **Wrong:** the right idea, why their answer does not work, and the trap that leads there, named plainly and without blame.
- Where an example helps, draw it from the examples `PREFERENCES.md` says the learner relates to, in a clause, not a paragraph.
- The `summary` is two or three sentences: what they have down, the one thing to work on, and that a retake on just that is coming.

## Write the grades

1. **Draft first:** write the grades to `drafts/grades-NNNN-sN.json`, named after the quiz and the submission, exactly as `FORMATS.md` shows: one entry per quiz item, in the quiz's order, including unanswered items, and feedback that is never empty.
   Never put a draft in `grades/`.
2. **Have it reviewed** in the review loop below, and wait for each review before you go on.
3. **Write the final file once,** with the Write tool and never the shell, to `grades/NNNN-sN.json`.

## The review loop

The `grade-reviewer` subagent reads the draft grades with a fresh context and a checklist, the way the learner will read them.

1. **Start the reviewer** with the Agent tool and a short task message: the paths of the draft grades, the quiz, its key and the submission.
   Do not pass it your own reasoning; the point is a reading without it.
   Wait for its report before you do anything else.
2. **Revise:** fix every finding in the draft, or write down why a finding is wrong.
3. **Review again** if you changed anything; stop after at most two reviews in all, or as soon as a review reports `Findings: 0`.
4. **Record the loop** in `review-records/NNNN-sN-grade.md`: how many reviews ran, each finding by check and item, and what you changed for it or why you did not.

## Remember what to retest

The grades are the learner's memory of what they still need, so record it where the quiz skill will find it for a retake.

- Write a learning record, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` and named as `FORMATS.md` shows, for each misconception the grades show and for any real understanding of something non-trivial.
- For a `partial` verdict, record exactly which part was wrong, so a retake retests only that part and not what they already got right.
- Update `NOTES.md` with what the learner now knows and a short "to retest" list: the ideas they got wrong or partly wrong, each with its quiz item.

## Finish

Finish in the chat with the summary and an offer to retake just what they missed, as often as `PREFERENCES.md` asks for.
Never change a verdict because the learner asks to change an answer after handing it in; a retake is how they show they have it now.
Never edit `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.
