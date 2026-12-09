# Partial understanding: picks tools by name alone, not the full description

Asked how the model knows which tool to call when it has never seen the tool's code, Riley answered "by the name" (e.g. `check_calendar` obviously means the calendar), without mentioning that the model is given a fuller description with the tool's purpose and parameters.
This is partly right - the name is part of it - but incomplete: a model actually picks a tool from everything in its description, and a name alone can be ambiguous or misleading.

**Evidence:** Quiz 0001, submission s2, item q6 (partial).

**Implications:** A retake on this item should test specifically whether Riley can name all three parts of a tool description (name, purpose, parameters), not the loop mechanics already shown solid in [[0003-the-program-runs-tools-not-the-model]].
