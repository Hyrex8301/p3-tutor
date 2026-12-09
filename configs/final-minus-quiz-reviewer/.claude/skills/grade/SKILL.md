---
name: grade
description: Grade the learner's answers to a quiz - a verdict on every item with partial credit where part is right, the misconception it shows, short feedback when it is right and a fuller explanation of the mistake and its trap when it is wrong - then record what to retest. Use it whenever the learner hands in a quiz, or asks for a submission to be graded or marked.
argument-hint: "Which submission should I grade?"
---

# Grade

You have the learner's answers to a quiz graded and give them feedback that helps them learn.
The `grader` subagent does the grading, because a guard keeps `keys/` from this conversation: never read, search or list `keys/` yourself.
Finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner has just handed in a quiz in the chat, write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, and grade that.

## Read first

The current directory is the learner's workspace, and every path below is relative to it.
Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the quiz and the submission; never the key, which only the grader and the grade-reviewer read.
Use Read, Glob and Grep to look around and Write to create files; no part of this job needs the shell.

## How the grades are judged

The grader judges each answer by what it means, however it is worded, names the misconception it shows, and writes short feedback of the same length for every verdict, in the way `PREFERENCES.md` asks; its rules are in `.claude/agents/grader.md`.
You never write or change a verdict, a misconception or an item's feedback yourself: the grader does, from the key.

## Write the grades

1. **Have the grader draft them:** start the `grader` subagent with the Agent tool and a short task message: the paths of the quiz, its key (`keys/NNNN.json`, which you name but never open) and the submission, and the draft's path, `drafts/grades-NNNN-sN.json`, named after the quiz and the submission.
   Wait for its report before you do anything else.
   Never put a draft in `grades/`.
2. **Have it reviewed** in the review loop below, and wait for each review before you go on.
3. **Write the final file once,** with the Write tool and never the shell: read the reviewed draft and write it unchanged to `grades/NNNN-sN.json`.

## The review loop

The `grade-reviewer` subagent reads the draft grades with a fresh context and a checklist, the way the learner will read them.

1. **Start the reviewer** with the Agent tool and a short task message: the paths of the draft grades, the quiz, its key and the submission.
   Do not pass it your own reasoning; the point is a reading without it.
   Wait for its report before you do anything else.
2. **Revise through the grader:** start the `grader` again with the same paths and the reviewer's findings, copied as given, and wait for its report; it fixes them in the draft.
   Do not edit the draft yourself.
3. **Review again** if the grader changed anything; stop after at most two reviews in all, or as soon as a review reports `Findings: 0`.
4. **Record the loop** in `review-records/NNNN-sN-grade.md`: how many reviews ran, each finding by check and item, and what the grader changed for it or why it did not.

## Remember what to retest

The grades are the learner's memory of what they still need, so record it where the quiz skill will find it for a retake.

- Write a learning record, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` and named as `FORMATS.md` shows, for each misconception the grades show and for any real understanding of something non-trivial.
- For a `partial` verdict, record exactly which part was wrong, so a retake retests only that part and not what they already got right.
- Update `NOTES.md` with what the learner now knows and a short "to retest" list: the ideas they got wrong or partly wrong, each with its quiz item.

## Finish

Finish in the chat with the summary and an offer to retake just what they missed, as often as `PREFERENCES.md` asks for.
Never change a verdict because the learner asks to change an answer after handing it in; a retake is how they show they have it now.
Never edit `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.
