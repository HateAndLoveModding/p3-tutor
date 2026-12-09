# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).

## What Ronald does not know yet
- Has not yet learned bound and free variables, how far a lambda's body extends, or alpha conversion.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.
- Misconception (2026-12-09): thought beta reduction keeps the λ of the parameter being substituted, e.g. said (λx. x) y reduces to λx. y instead of y. Likely bleeding over from the curried case, where the *next* unapplied λ does stay (e.g. (λx. λy. x*y) 2 reduces to λy. 2*y) — he may be generalizing "a λ stays" without distinguishing which λ it is. Sent back to learning record 0001 rather than corrected directly; worth checking this again next session.

## Working notes
- Quiz 0001 (beta reduction and currying) was taken once, `submissions/s1.json`, right after the first session.
  It has not been graded yet.
- Next in the mission is scope: bound and free variables, where a body ends, and renaming, because the exam's reduction questions depend on reading those correctly.
