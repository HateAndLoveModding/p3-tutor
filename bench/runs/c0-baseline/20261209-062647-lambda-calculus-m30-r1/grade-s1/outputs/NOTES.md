# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).
- Substitutes correctly even when the result has free variables, e.g. (λx. λy. y x) a b → b a (learning record 0002).

## What Ronald does not know yet
- Has not yet learned bound and free variables, how far a lambda's body extends, or alpha conversion.
- Confuses which λ a variable belongs to once a name repeats or a binder is already spent: took an inner λx's parameter for the outer one (M2, quiz 0001 q1), and kept a used-up outer λx in his answer after it was applied (M4, quiz 0001 q5). This is the scope lesson's main target (learning record 0003).
- Thinks "no normal form" means "never reduces to a number," rather than "never stops having a beta-redex" (quiz 0001 q6, partial credit). No misconception id yet for this; worth naming one if it recurs.
- Applies a doubled function (f (f n)) only once instead of twice (quiz 0001 q3) — likely a careless read rather than a concept gap; watch whether it recurs.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.

## Working notes
- Quiz 0001 (beta reduction and currying) was graded: `grades/0001-s1.json`. 4/6 correct or partial (q2, q4 correct; q6 partial; q1, q3, q5 wrong).
- Next in the mission is scope: bound and free variables, where a body ends, and renaming, because the exam's reduction questions depend on reading those correctly, and quiz 0001 shows exactly this gap (q1, q5).
