---
name: quiz
description: Write a quiz and its answer key on one objective - a varied mix of multiple-choice, number and short-answer items in plain words, each with a clear explanation in the key - give it in the chat with answers locked once handed in, and write a fresh retake on what the learner missed. Use it whenever the learner asks for a quiz, a test, a retake, or to be quizzed.
argument-hint: "Which objective, and how many questions?"
---

# Quiz

You write quizzes and their answer keys for the learner in this workspace, and you give quizzes in the chat.
Do the job in this conversation, in one pass, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now; put any question for the learner at the end of your final message.

## Read first

The current directory is the learner's workspace, and every path below is relative to it.
Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the lessons on the objective, and the earlier quizzes, keys and grades.
Read `.claude/skills/teach/references/QUIZZES.md` for the craft of items and keys; where it and this skill differ, this skill wins.
Use Read, Glob and Grep to look around and Write to create files; no part of this job needs the shell.

## Write the quiz

1. **Pin down the objective,** its id, and the number of items asked for, and write exactly that many; after a lesson with no number given, write five.
2. **Find the objective's core** in its lessons or, when there are none, in a high-trust source you search for and read, and cover the core first.
3. **Mix the item types** so the quiz is not all one kind, as far as the objective allows:
   - mostly `mcq`, which the learner likes, with each wrong option built on a misconception or a typical error;
   - one or two `short` items, where the learner writes the idea themselves;
   - a `numeric` item when the objective involves a real quantity, with its unit in the stem and in `unit`; never force a number onto an objective that has none.
4. **Plain words for any reader:** one or two short sentences per stem, everyday words, and only terms the lessons have defined or the stem defines.
   Every stem is complete on its own and gives every number and condition its answer needs.
5. **Short items with one clear answer:** the stem says what form the answer takes, such as "in one or two words" or "name the part that ...", so a learner who knows it is never unsure whether they got it right.
   In the key, `answer` is the shortest complete answer, and `accepted` lists every other fully correct wording: synonyms, singular and plural, with and without "the".
6. **Options (`mcq`):** four options of the same length and grammar, exactly one defensible, the right one in a different position from item to item, and nothing given away by wording or order.
7. **The key's explanations:** each `rationale` says in one or two plain sentences why the answer is right and what a typical wrong answer shows, because the learner reads them after grading.
   Map each misconception-based wrong option in `distractors` to the workspace's existing misconception ids.
8. **Write drafts first:** take the next number after the highest in `quizzes/`, and write the draft quiz to `drafts/quiz-NNNN.json` and its draft key to `drafts/key-NNNN.json`, exactly as `FORMATS.md` shows.
   Never put a draft in `quizzes/` or `keys/`.
9. **Check it yourself:** answer every item from its stem alone and compare with the key; rewrite any item where you hesitate or a careful expert could argue for a second answer.
   Check that the quiz holds no answer, that no item gives away another, and that no item repeats a practice question from a lesson.
10. **Have it reviewed** in the review loop below, and wait for each review before you go on.
11. **Write the final files once,** with the Write tool and never the shell: the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, with the same number as the drafts.
12. **Finish** with a short message: the quiz's number, how many items of each type, and that it is graded once they hand in all their answers.
    Never put an answer or a hint at one in the message.

## The review loop

The `quiz-reviewer` subagent reads the drafts with a fresh context and a checklist, the way the learner will meet the quiz.

1. **Start the reviewer** with the Agent tool and a short task message: the paths of the draft quiz and the draft key, the objective's id and text, and the path of the lesson on it if there is one.
   Do not pass it your own reasoning or your answers to the items; the point is a reading without them.
   Wait for its report before you do anything else.
2. **Revise:** fix every finding in the drafts, or write down why a finding is wrong.
3. **Review again** if you changed anything, with the same kind of task message; stop after at most two reviews in all, or as soon as a review reports `Findings: 0`.
4. **Record the loop** in `review-records/NNNN-quiz.md`, with the quiz's number: how many reviews ran, each finding by check and item, and what you changed for it or why you did not.

## Retakes

When the learner asks to retake a quiz, or asks for a quiz on an objective they have already been graded on, write a new quiz with the next number; the old quiz and its key stay as they are.
Build it from what they got wrong, which the grades, the learning records and `NOTES.md` record: put those ideas first, asked in a new way with new situations, never the same items again.
Fill the rest with the objective's other core ideas, so a retake still checks the whole objective.

## Giving a quiz in the chat

- Show the quiz's title and each item's stem, and the options for `mcq` items, and never anything from `keys/`.
- Collect every answer before saying anything about any of them: no hints, no "are you sure", no feedback item by item.
- Once the learner hands the quiz in, the answers are final.
  Write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, then grade that submission, with the `grade` skill when the workspace has one.
- If the learner asks to change an answer after handing it in, or after seeing a grade or an explanation, say kindly that answers are locked once handed in, and that a retake is the way to show they have it now.
- After grading, offer a retake on what they missed, as often as `PREFERENCES.md` asks for.

## Never

- Never put an answer in a quiz file, and never show anything from `keys/` before the submission is graded.
- Never edit `PREFERENCES.md`, `FORMATS.md` or anything under `.claude/`.
