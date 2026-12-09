# The model never runs a tool itself, and has no memory of its own

Grading quiz 0001 (submission s1) answered the open question from record [[0002-the-agent-loop]]: Riley does not yet see that the program, not the model, runs each tool, and that every tool call ends that model call. Riley picked "the model read the calendar entries by opening the booking system on its own" (q2) and counted a three-tool-call request as one model call (q4) instead of four, both signs of the same belief (M4) that the model can reach out and act, not just ask the program to act.
A second, separate belief (M3) showed up in q6: that the model "remembers on its own which tool it picked... in earlier sessions." Riley correctly did not pick the matching wrong option in q1, so M3 is inconsistently held rather than a settled belief.

**Evidence:** quiz 0001, submission s1, items q2, q4 (M4) and q6 (M3).

**Implications:** Teach or re-explain the loop with the model call boundary made explicit - each call ends the moment the model requests a tool, and the program is what runs the tool and starts the next call. M3 should also be addressed before the mission reaches context and memory, since memory there is explicitly something the program manages, not the model.
