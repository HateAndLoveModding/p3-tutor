# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).
- Can reduce to a free-variable application, such as (λx. λy. y x) a b to b a, and recognize it as already in normal form (learning record 0002).

## What Ronald does not know yet
- Has not yet learned bound and free variables, how far a lambda's body extends, or alpha conversion.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.
- Tends to stop before tracing every reduction step: on a nested application like f (f n) he applied f only once, and he defined "normal form" as "ends in a number" rather than "no more reductions possible" (quiz 0001, items q3 and q6).

## Misconceptions still open
- M2: treats an inner lambda's parameter as the same variable as an outer lambda of the same name, instead of a fresh parameter that shadows it (learning record 0003, quiz 0001 q1). Scope and shadowing, next in the plan, should target this directly.
- M4: believes that applying a curried function to its first argument leaves the outer parameter still open for reuse, rather than consumed (learning record 0004, quiz 0001 q5).

## Working notes
- Quiz 0001 (beta reduction and currying) was graded on 2026-12-09: `grades/0001-s1.json`. 2 correct (q2, q4), 2 partial (q3, q6), 2 wrong (q1, q5).
- Next in the mission is scope: bound and free variables, where a body ends, and renaming, because the exam's reduction questions depend on reading those correctly, and it is exactly where M2 (q1) comes from.
