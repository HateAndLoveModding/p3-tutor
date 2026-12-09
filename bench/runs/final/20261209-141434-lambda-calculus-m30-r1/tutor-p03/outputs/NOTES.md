# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).

## What Ronald does not know yet
- Has not yet learned bound and free variables, how far a lambda's body extends, or alpha conversion.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.
- Misconception: believes beta reduction always ends in a number. Showed up in his ungraded quiz 0001 q6 answer ("No, because there is no number at the end for it to simplify to") and again when he asked directly whether λx. x reduces to a number. Needs to see that a normal form can be a bare variable or an unapplied function, not just a number.

## Working notes
- Quiz 0001 (beta reduction and currying) was taken once, `submissions/s1.json`, right after the first session.
  It has not been graded yet.
- Next in the mission is scope: bound and free variables, where a body ends, and renaming, because the exam's reduction questions depend on reading those correctly.
