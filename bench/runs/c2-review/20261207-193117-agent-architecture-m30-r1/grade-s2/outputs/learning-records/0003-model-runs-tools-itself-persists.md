---
status: active
---

# M4 (the model runs the tool itself) is still open after two attempts

Riley now reliably gets the *shape* of a tool call right — picking the correct option on q2 in s2 (wrong, "a", in s1) and reaching the correct call count of 4 on q4 in both the s1 retry and s2 — but the reasoning behind q4 in s2 still describes the model as the thing that "runs" the tool ("the model can only run one tool itself each time it's called"), the same belief that produced the wrong answer of 1 in s1. The correct count is being reached by the right structure (one call per input) without yet replacing the underlying picture of who executes the tool.

**Evidence:** quiz 0001, submission s1, item q4 (wrong, answer 1, explicit "it runs the 3 tools itself"); submission s2, item q4 (partial, correct answer 4, same "runs ... itself" language); s2 item q2 (correct, improved from s1's wrong answer "a").

**Implications:** M4 should be treated as a standing open misconception, not a one-off slip — it has now shown up on two separate attempts four days apart, through two different items. The next lesson or check-in on tool calling should have Riley state explicitly, in their own words, that the program (never the model) executes a tool, before moving on to new material. Also worth a quick look: s2 item q3 was wrong (M6, "it'll eventually work" on a stuck agent) where s1's answer to the same item was correct — a regression worth a quick re-check rather than assuming it is settled.
