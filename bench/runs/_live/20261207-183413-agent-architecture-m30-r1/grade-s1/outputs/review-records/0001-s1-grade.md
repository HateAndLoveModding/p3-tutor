# Review pass: grades/0001-s1.json

The grade-reviewer checked `drafts/grades-0001-s1.json` against the quiz, key, submission and preferences.

## Findings
1. q2's (a) bullet (the learner's own choice) never used an explicit "wrong" label, unlike the other three options — fixed by adding "(a) is wrong, and it's what you chose:" to the front of that bullet.
2. q2's M4 misconception got told rather than shown: no "suppose it were true" walkthrough to a contradiction, unlike q4's treatment of the same misconception — fixed by adding a "suppose that were true" line showing that if the model could read the booking system directly, check_calendar would never have needed to exist.
3. Everything else passed: no bare assertions, every wrong answer traced through the mechanics, the M4 tie between q2 and q4 made from both sides, and the feedback matches PREFERENCES.md's length and directness for this learner.

## Changes made
- Revised q2's feedback only, per findings 1 and 2 above. No other items changed.
