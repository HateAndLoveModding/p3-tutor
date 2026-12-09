# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).

## What Ronald does not know yet
- Taught bound/free variables, lambda body extent, and alpha-conversion in lesson 0001 (objective O2, 2026-12-09); mastery is not yet confirmed — ask for `/quiz` on this lesson before assuming it stuck.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.

## Working notes
- Quiz 0001 (beta reduction and currying) was taken once, `submissions/s1.json`, right after the first session.
  It has not been graded yet, but its q1 and q5 misses were diagnostic enough to drive lesson 0001's worked examples directly:
  - q1, `(λx. (λx. x) 4) 9` (answered 9, not 4): misread which λx the lone x binds to — missed that the inner λx shadows the outer one. This became Section 1's worked example.
  - q5, `(λx. λy. x) 7` (answered `λx. λy. 7`, not `λy. 7`): kept the outer λx after it had already been applied, suggesting the outer body's extent (the whole `λy. x`) was not tracked. This became Section 2's worked example.
- Lesson 0001 (`lessons/0001-bound-free-and-alpha-conversion.html`, objective O2, 30 min) covers bound vs. free variables, where a λ's body ends, and alpha-conversion/capture avoidance. A matching cheat sheet is at `cheatsheets/bound-free-and-alpha-conversion.html`.
- Next in the mission, once O2 is confirmed with a quiz: translating let and flet expressions into lambda expressions.
