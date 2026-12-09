# Tool selection: knows the name matters, not yet that the model reads the whole description

Asked how the model knows which tool to call without seeing its code, Riley answered that it goes by the tool's name, which is only part of the answer: the model reads the whole description, including what the tool does and its parameters, and matches that to the request.
A name alone can mislead when it is vague or two tools sound similar, so the next session should show a case where a name-only match would pick the wrong tool.

**Evidence:** quiz 0001, submission s2, item q6 (partial).
