# Each step of the agent loop is a separate model call

Riley correctly counted 4 model calls for a 3-tool request (one call per tool request, plus one for the final answer), resolving the open question from learning record 0002 about whether each step is a separate call. This is a real improvement from four days earlier, when the same quiz drew "1 call" with the model "running the 3 tools itself." The wording still slips ("it runs check_calendar") where "requests" or "calls for" would be precise — the model asks for a tool, the program executes it — so that phrasing is worth tightening in the next session even though the underlying count and structure are now right.

**Evidence:** quiz 0001, submission s1 (q4, wrong: answered 1) vs. submission s2 (q4, correct: answered 4), four days apart.

**Implications:** The program-runs-the-tool distinction (M4) looks corrected for the counting task; still worth watching for in looser explanations, since the "runs" wording shows the old framing hasn't fully gone away even though the arithmetic now reflects the right model.
