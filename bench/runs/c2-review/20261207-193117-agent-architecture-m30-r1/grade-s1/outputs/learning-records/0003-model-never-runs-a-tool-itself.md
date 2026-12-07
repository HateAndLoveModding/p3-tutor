# The model requests a tool; it never runs one itself

Riley correctly identified the agent loop structure and the need for a stopping condition (quiz 0001, q1 and q3), but twice treated the model as if it carries out a tool's actual work: picking the option where the model opens the booking calendar itself (q2), and reasoning that the model "runs the 3 tools itself" inside one call to explain a model-call count of 1 instead of 4 (q4). This is misconception M4, held firmly enough to drive both an MCQ pick and an independent numeric answer.

Riley also added, unprompted, that the model "remembers on its own which tool it picked for questions like that in earlier sessions" (q6) — misconception M3, the same belief behind the wrong option correctly avoided in q1. M3 and M4 are a plausible pair: believing the model can act on the world directly (M4) makes it a short step to also believing it retains state across sessions on its own (M3), since both treat the model as more autonomous than it is.

**Evidence:** quiz 0001, submission s1, items q2, q4, q6 (graded in `grades/0001-s1.json`).

**Implications:** M4 and M3 are both still open. The next session on this material should have Riley trace a tool call step by step (model emits a request → program runs the tool → program calls the model again with the result), naming which side — model or program — does each step, until the "model never runs a tool, and has no memory outside what's fed to it" boundary is automatic.
