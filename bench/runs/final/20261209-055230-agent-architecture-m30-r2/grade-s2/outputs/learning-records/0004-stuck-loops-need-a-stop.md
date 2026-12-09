---
status: active
---

# A stuck agent loop will not fix itself without a stopping condition

On quiz 0001 (q3), Riley picked "no change; left to run longer, it will eventually fix the bug" for a coding agent that had already repeated the same edit and the same failing test for 40 steps, all still in context. This shows M6: the belief that enough identical steps will eventually stumble onto a fix, rather than seeing that a model fed the same stuck history keeps producing the same kind of guess, and that something has to change the loop's input (or stop it) for the outcome to change. Riley picked the step-limit safeguard correctly on this same item's near-neighbor options, but not as the chosen answer.

This matters directly for the makerspace assistant mission: a runaway loop on the small model budget is not just slow, it is a real cost, so a stopping condition (a step limit that reports back) is a design decision Riley will need to defend at the design review, not a nice-to-have.

**Evidence:** quiz 0001, submission s2, item q3.

**Implications:** M6 is open. A future lesson or quiz on workflows vs. agents should include an explicit cost/stopping-condition angle, since Riley's mission ties loop runaway to real sponsor budget.
