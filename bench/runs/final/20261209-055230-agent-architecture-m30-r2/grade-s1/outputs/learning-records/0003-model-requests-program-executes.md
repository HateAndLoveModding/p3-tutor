# The model requests a tool; it does not run it

Quiz 0001 (submission s1) shows the gap flagged as open in [the agent loop](0002-the-agent-loop.md): Riley does not yet reliably separate the model's role from the program's.
On q2, Riley picked the model "opening the booking system on its own" rather than the model outputting a request that the program executes.
On q4, Riley answered that the model was called once and "runs the 3 tools itself," instead of recognizing four separate model calls (one per tool request, plus the final answer).
Both answers show the same misconception, M4: that the model carries out an action itself rather than asking the program to carry it out.

Riley does correctly reject the related idea that the model automatically remembers things on its own in q1 (rejecting automatic cross-session memory, option (b)), but the same belief resurfaced in q6's answer about tool selection, where Riley added that the model "remembers on its own which tool it picked... in earlier sessions."

**Evidence:** quiz 0001, submission s1, items q2, q4 (misconception M4) and q6 (misconception M3, despite correctly rejecting it in q1).

**Implications:** Before moving on to context and memory, Riley would benefit from tracing the q4 scenario call by call (as the grading feedback suggests), to see the three tool executions sitting outside the model's own calls.
M3 (unprompted belief in automatic cross-session memory) is worth watching for again once the context-and-memory lesson introduces real memory features, since Riley may need to distinguish "the program saved and re-fed this" from "the model just knows."
