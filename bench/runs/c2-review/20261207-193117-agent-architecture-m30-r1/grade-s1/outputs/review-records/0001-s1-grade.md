# Review pass: grades/0001-s1.json

The `grade-reviewer` subagent checked `drafts/grades-0001-s1.json` against `quizzes/0001.json`, `keys/0001.json` and `submissions/s1.json`.

## Findings and what changed

1. **q5 bare assertion** — the "Missing" bullet named the gap without its reason in the same bullet (the reason was deferred to a separate "Why" bullet). Fixed: folded the reason into the "Missing" bullet itself.
2. **q2 misconception not grounded in a concrete trace** — the M4 bullet for option (a) stayed abstract ("the text they produce is just tokens...") instead of tracing the actual check_calendar(laser cutter, tomorrow) lookup. Fixed: rewrote the bullet to trace what the model outputs, what the program does with it, and what "suppose it could" would require, parallel to q4 and q6.
3. **q2 and q4 ran long relative to preference** (PREFERENCES.md asks for a couple/few sentences per option or part). Fixed: consolidated q4 from four bullets making the same M4 point into three, and tightened q2's option-(a) bullet to one bullet that states the belief, the trace, and the contradiction without repeating itself elsewhere.
4. No findings on: every item graded in order, bullets elsewhere carrying their own reasons, wrong answers walked through concretely, and the M4 (q2/q4) shared-misconception cross-reference.

No findings were left unaddressed — all three were applied directly to the draft before finalizing.
