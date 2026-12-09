# Misconception M4: thinks the model runs tools itself, in one call

Riley's answers on q2 and q4 of quiz 0001 both show M4: that the model directly carries out a tool's action (opening the calendar itself) and that several tool uses can happen inside a single model call. In fact the model only ever outputs a request naming a tool and its arguments; the program runs it for real, and each tool call plus the final answer is its own separate call to the model.

**Evidence:** quiz 0001, submission s1, item q2 (wrong, picked "the calendar entries, which it read by opening the booking system on its own") and item q4 (wrong, answered 1 model call instead of 4).

**Implications:** A retake should retest both halves separately: that the model cannot execute tool code itself, and that every tool request is a distinct model call to count.
