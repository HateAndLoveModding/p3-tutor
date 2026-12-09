# Review pass: grades 0001-s2

The `grade-reviewer` subagent reviewed `drafts/grades-0001-s2.json` against the quiz, key and submission.

## Findings and what changed

1. **q4 verdict was wrong.** The draft marked q4 `correct`, but the response pairs the right number (4) with an added claim - "the model can only run one tool itself each time it's called" - that puts the model in the role of running the tool, contradicting q2's answer. Per FORMATS.md, a right answer with a wrong added claim is `partial`, not `correct`. Changed verdict to `partial`, misconception to `M4`, and rewrote the feedback to call out the wrong claim explicitly and walk it through against the stem's three tool calls, rather than only noting it "slightly blurs who runs the tool."
2. **q4 feedback had no bullet structure.** The draft's q4 feedback was one unbroken paragraph, unlike every other item, which breaks PREFERENCES.md's "bullet points of what is right, what is wrong, and the why" rule for Grade. Fixed by splitting into Right / Wrong / Why bullets, consistent with the rest of the file.
3. **q3's walkthrough only restated the stem's own facts** rather than offering an independent example of the misconception failing. Added a short analogy (rerunning the same recipe and expecting a different cake) alongside the stem-based walkthrough, matching the treatment q1 and q6 already had.
4. Findings 1 and 2 (no shared-misconception check beyond q3, no bare assertions) came back clean and needed no change.

## Not changed

None of the reviewer's findings were disputed; all were applied as above. The summary was also rewritten to reflect q4's corrected verdict and to name M4, alongside M6, as the misconceptions still open.
