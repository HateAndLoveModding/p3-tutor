# Open misconception: the model runs tools itself, not just requests them

On quiz 0001 (submission s1), Riley twice treated a tool call as something the model carries out inside one call — picking "the calendar entries, which it read by opening the booking system on its own" in q2, and reasoning in q4 that the model "runs the 3 tools itself and answers" in a single call. This is M4: the model only ever outputs a request naming a tool and its arguments; the surrounding program runs the real code and feeds the result back on the next call. Riley correctly answered q1 (the agent loop itself) and q3 (why a step limit stops a stuck loop), so the loop's shape is solid — what's missing is that each tool use costs a separate model call, which matters directly for the makerspace assistant's budget.

A second, narrower slip showed in q6: Riley added, unprompted, that the model "remembers on its own which tool it picked... in earlier sessions" (M3, automatic cross-session memory) — the same belief Riley correctly rejected as option (b) in q1. This looks like a slip rather than a settled belief, since it was rejected outright moments earlier in the same quiz.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (M4); item q6 (M3, alongside correct rejection of the same idea in q1).

**Implications:** Before moving on to context and memory (next in the mission per NOTES.md), Riley should re-derive, call by call, what the model receives and outputs for a multi-tool request — this fixes M4 and sets up memory as something the program must build, not something the model has by default.
