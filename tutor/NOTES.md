# Notes

## What the learner knows

- Lambda calculus: beta reduction, free and bound variables, and let translation (stated by the learner, 2026-12-09).

- Can trace normal versus applicative order, applies Church-Rosser, counts duplicated work, and writes G for Y (quiz 0001 s1, q1-q4).

## Open misconceptions

- M5: expects Y to work under call by value; does not yet place the loop in eager evaluation of x x before G runs (quiz 0001 s1, q7, q8).
- Unclear why a self-naming definition (FAC inside its own body) is invalid (q6 blank), and missed that the base case needs a Y unfolding (q5).

## Working notes

- 2026-12-09: Lesson 0001 on the Y combinator and normal versus applicative order (objective O1). No MISSION.md yet, so examples used Python and a small interpreter. Misconception ids used in the lesson plan: M1 strategies change the answer, M2 applicative is never worse, M3 Y G reduces literally to G (Y G), M4 Y calls itself by name, M5 base case stops Y under call by value, M6 Z computes something different from Y.
- 2026-12-09: Quiz 0001 on O1 (8 items). New misconception id M7: eta-expanding anywhere around Y delays the loop (wrapping the whole body in λv instead of the self-application x x).
- 2026-12-09: Asked what the notation `λf.λn. IF (= n 0) 1 (* n (f (- n 1)))` means. Lesson 0001 used prefix-notation built-ins (IF, =, *, -) without defining them; define that notation in future lambda-calculus lessons.
