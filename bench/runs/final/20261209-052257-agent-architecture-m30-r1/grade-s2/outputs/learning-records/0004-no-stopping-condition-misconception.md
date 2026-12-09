---
status: active
---

# Open misconception: an agent loop doesn't need a stopping condition

On a scenario where a coding agent made the same failing edit for 40 straight steps, Riley chose "no change; left to run longer, it will eventually fix the bug" over a step limit (quiz 0001 q3). This is M6: the belief that enough steps or time will resolve a stuck loop, rather than seeing that repetition with no new information just repeats the same failure. This connects directly to the mission's budget constraint - an unbounded loop is also an unbounded cost.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, M6).

**Implications:** When next covering agent loops or safeguards, have Riley trace a stuck loop step by step (as the grading feedback for q3 suggests: steps 41-45 with no new information) to see M6 fail on its own terms, then connect stopping conditions to the mission's model-budget constraint.
