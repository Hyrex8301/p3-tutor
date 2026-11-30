# The model requests a tool, it doesn't run it - M4 still open

Riley traced the agent loop correctly on paper for learning record 0002, but quiz 0001 shows the slip returns under question pressure: picked "the calendar entries, which it read by opening the booking system on its own" (q2), and answered 1 model call on a question where the model requests three separate tools, assuming it ran all three itself inside one call (q4).
This misconception (M4) is the one to target before teaching context and memory, since where the model's turn ends (a request) and where the program's work begins (running the tool, feeding the result back, calling the model again) is the seam that memory and context design both sit on.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Worth a quick, concrete check early in the context/memory session - e.g. "what does the model see, and when is it called again?" - before building on it.
