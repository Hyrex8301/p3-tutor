# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

I changed a lot of skills and smaller things. I added bolder headings that gave a nice summary and all importnat information that you would need to skim the article. I wanted the quizes to be more diverse and I also changed the tutor to have more personal replies and feedback. The lesson changed to be less wordy and have more diagrams so it is easier to skim and still understand the lesson. All these changes ended up being much more expensive overall using 3M more tokens than before. The biggest difference i noticed was introducing the prefrences and eprsonality for the tutor. As far as cost goes the largest difference was the teach skill. This went up by almost 4M tokens. I gave a 5 on most criteria, 4 on quiz writing quality, feedback, guardrails, and a 3 on explains enough. The quailty moved up in c1-skills. 

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I wouldn't say that any of the reviewers earned its cost, as they were much more expensive and while some stuff was changed, it wasn't enough to justify the cost. So for lesson, it went from 9.25 million to 9.39 million tokens. which is about the same, but the time went from 15.5 to 35 minutes. And the price went from $3.39 to $5.61. The quiz went from about 0.6 million tokens to 1.39 million tokens, and it hit the 15-minute limit. So it didn't even reach the full amount of tokens. that it could have hit without hitting the limit. So we need to get this down, as we don't want it hitting the 15-minute limit because it won't be able to review everything. So I don't think that earned its cost either. The grading went from 0.71 million tokens to 2.09 million tokens, which is about 3 times as many. The lesson was able to catch technical correctness, as sometimes it used to overestimate stuff, but this was also found in the review. So if anything, the lesson review is the most worth it out of anything, because it didn't really cost too much more. It just cost more time, which I suppose is okay. As for the quiz loop, the difficulty went up, as it found multiple choice questions that had super easy answers and rewrote them around common misconceptions from the lesson. The grade loop shortened the feedback to make it all around the same length, regardless of whether it was wrong or right. And a lot of redundancies were cut. So the grade loop is also pretty nice and worth it, but it should be written like this from the first part without a review. So I think that the most important ones for the review are the lesson loop and the grade loop. And I could say they earn their cost, even though the grade loop was super expensive. I think it might still be worth it.
---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

Against my own ratings, the lesson did not get better. However, when I'm looking at it, I do think that the lesson did get better. I think overall the lesson looks and feels better, but if we're going specifically off ratings, it did not improve. The split cost an extra 5 minutes, and it went from $5.61 to $6.14 in teach. It also went from 9.39 million tokens to 10.68 million tokens in teach. When looking at my ratings and at the cost, I don't think I would pay that price again, as the ratings did not go up.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

The components that Final kept were all 10 components, and this included the guard and the grader. Originally, I said I wouldn't pay for the split again, but I decided to keep it just because I wanted quality over cost and incorrectness. So I essentially sacrificed it being faster and cheaper for having it be the quality that I was looking for, even if it takes a little bit longer and it costs more. I would say that the one thing that didn't pay off is the way that the tutor questions were handled. They clearly didn't reach the mark that I was looking for and somewhat fell short on fully answering my questions the way I wanted them to be answered. So I think those didn't need to be kept. I was expecting more personalization, while it also honestly being cheaper, and it ended up ranging from costing more to costing less per run. I guess it depended on what questions were asked, but I just didn't like the quality of the results that I was getting. I decided to fix this by letting the builder know. And I put in the things that I would want to plan next.


---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I am going to remove quiz reviewer, and before I run it, I am going to imagine that the quality will almost stay the exact same, and that the cost is going to go down since it was around 1.6 million tokens and takes around 11 minutes. So this will save a lot of time and cost, while I believe keeping the quality around the same. I think the other thing we could maybe remove is the grade reviewer, but we're going to stick with the quiz reviewer, as I think this is the weakest thing that we have right now. My prediction held, it had half the time and cost. This helps us claim that it was the same but cheaper, however it compares against a floor so some things might be missed. Overall, the time was down from 10.4 to 5.4 and cost 0.64 against 1.22.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The first one we are going to look at is teach. The baseline one 0 and the final one 2, and 0 of them were ties. I was able to tell each time 100%, and the reason because of this is that they felt more personable and I was able to skim through it. There was also a lot of bold on the final, and I also like that it wasn't densely packed with a lot of words, which is what I really tried to enforce, so I'm not too surprised I was able to tell which is which, so maybe I had some bias in that. The next one we are looking at is quiz. The baseline one 0, the final one 1, and one of them was a tie. I was able to tell 0% of the time, and since I wasn't really able to tell the difference, I didn't really have a reason for why any of them went over the other. If I were to choose why the final one, I would say it's because it was a little bit shorter than the other, which I like a little bit more. So when looking at the next one, which is going to be grade, the baseline one 4, the final one 11, and 9 of them were ties. So I was only able to tell 8% of the time with 2 out of 24 pairs. And the reason why the final one sometimes was because it was more personable and used my preferences to explain the topic, and it felt a little bit shorter and easier to read, which I enjoyed. Next up we have our tutor. The baseline one 5, the final one 4, and 3 of them are ties. So this is actually kind of what I expected, as I didn't really like the way the final was doing the tutor, and I was able to tell 25% of the time, and the main reason I could tell, because it usually didn't tell me anything except for saving notes, and that happened 3 out of the 12 of the times, which is something that I said we needed to fix earlier on. So I would definitely go with the baseline on this one instead of the final tutor. So everything was around what I expected. You could definitely swap in the baseline for some stuff while keeping the final for some other stuff.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

Final did not still beat baseline on lesson facts, as baseline had 4 of 4 while final had 3 of 4. The level fit, baseline had 4 of 5 and the final had 3 of 5. The quiz key agreement, baseline had 1 and the final had 0.75. The grade verdicts, we see 1 and 1. Misconceptions caught is 1 and 1. And tutor probes met has the baseline at 2 of 5 and the final at 1 of 5. Overall, I still like the way that the final felt in the lesson. Although it was missing some stuff, I liked the way I was able to skim through it and see the bold, and everything seemed to be broken up in a way that I was able to easily learn. So I think the final still wins on that. However, just looking at sheer numbers, the baseline was better overall. On agent architecture final won grading but on sport climbing it won nothing so the gain was smaller.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

Me and the judge agreed on 7 of the 10 items. So for the first one, I said yes, worded differently. For the second one, I said it was missing. And the third one, I also said it was missing, while the judge said they were present. While for 4, I said yes, just not directly stated, and the judge said it was missing. And for everything else, we agree. So all 3 of the disagreements were on less facts. And if we look at F3.4, for example, the judge says a bigger window costs more and can crowd out what matters, but never says that details buried in a long context are used less reliably, nor that more context adds time. I counted it as present, even though it wasn't directly said, because I was able to use context clues to put that together. So the majority of the time when we disagreed, it was because I was reading it and having to put together context clues and trying to remember from a 30-minute learning session.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

What I tried is to run with Haiku instead of Sonnet. Only on the lesson writer, lesson reviewer, and grade reviewer. And with no quiz reviewer. We got rid of that. So I would be more likely to see a drop in the lesson quiz and grading, but the tutor replies use the same setup in both of them, so they should stay around the same. After this run was complete, out of all jobs, the final was $9.85, while the cheaper model was $6.43, or 35% less. The token cost was 26% fewer, going from 14 million to 10.4 million, and the time it took went from 71.1 minutes down to 47 minutes, which is 34% less. The largest savings were in the lesson and the quiz, and the grading saved $0.58. However, the cheaper model made the same grading mistake in both runs. It graded the answer as correct where the true grade is partial. However, I think due to it costing so much less and taking a lot less time, I think it would be worth it to include it.
