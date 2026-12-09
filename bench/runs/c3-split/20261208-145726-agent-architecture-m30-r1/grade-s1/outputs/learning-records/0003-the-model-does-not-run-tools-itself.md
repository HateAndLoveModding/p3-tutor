# The model does not yet see that it never runs a tool itself

Learning record 0002 left open whether Riley sees that the program, not the model, runs each tool, and that every tool result costs a separate model call. Quiz 0001 answers both, and the answer is no, not yet: on q2, Riley picked the option where the model reads the calendar by opening the booking system itself, and on q4, counted only 1 model call by reasoning that the model "runs the 3 tools itself and answers" in one turn, instead of 4. The same belief (M4) explains both misses, so it's one gap, not two: Riley does correctly describe the loop in general (q1, q3), including why a stopping condition matters, but pictures the model as able to execute an action rather than only request one.

A second, weaker belief also showed: on q6, after correctly describing tool descriptions, Riley added that the model "remembers on its own which tool it picked for questions like that in earlier sessions" — the same automatic-memory belief (M3) that was a wrong option Riley correctly rejected on q1. It isn't strong enough yet to drive a wrong MCQ pick, but it surfaced unprompted in free-response reasoning.

**Evidence:** quiz 0001, submission s1 — q2 (wrong, M4), q4 (wrong, M4), q6 (partial, M3).

**Implications:** M4 is the priority misconception to re-teach before the next quiz attempt (s2, taken four days later from memory, is still ungraded and will show whether this persisted). A good next exercise is tracing the q4 scenario call-by-call on paper. M3 is secondary and only shows under free response, not multiple choice — worth a quick check next session rather than a full re-teach.
