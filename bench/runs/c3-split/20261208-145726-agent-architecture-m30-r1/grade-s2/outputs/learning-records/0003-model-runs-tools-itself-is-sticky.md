---
status: active
---

# The "model runs tools itself" misconception (M4) is improving but not gone

Riley's first attempt at quiz 0001 (`submissions/s1.json`, the day of the agent-loop lesson) got q2 wrong by picking the option where the model opens the booking system itself, and got q4 wrong with the reasoning "it runs the 3 tools itself" - both M4. On the second attempt four days later (`submissions/s2.json`, graded in `grades/0001-s2.json`), q2 is now correct, but q4's answer still carries M4 in its reasoning ("the model can only run one tool itself"), even though the final number (4) came out right.

**Evidence:** quiz 0001, submission s2, item q4 (partial, M4); compare submission s1, item q2 (wrong, M4) and item q4 (wrong, M4).

**Implications:** M4 has partly receded - q2's version of it is fixed - but it still surfaces when Riley reasons about the tool-call count, just folded into otherwise-correct arithmetic instead of producing a wrong number. [[0002-the-agent-loop]] established the loop shape; the next check should isolate whether Riley can state, unprompted and without a number to anchor on, that the program (not the model) executes every tool call.
