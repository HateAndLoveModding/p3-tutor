# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).

## What Ronald does not know yet
- Has not yet learned bound and free variables, how far a lambda's body extends, or alpha conversion.
- Has not yet translated let or flet expressions into lambda expressions.
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through.

## Working notes
- Asked whether beta reduction "always ends with a number", using λx. x as the example; he assumed every reduction bottoms out in a number. Corrected: a reduction stops at a normal form, which can itself be a function (no redex left), and λx. x is already in normal form — it does not reduce to a number at all. Watch for this assumption resurfacing on exam-style questions where the result is a function, not a numeral.

- Quiz 0001 (beta reduction and currying) was taken once, `submissions/s1.json`, right after the first session.
  It has not been graded yet.
- Next in the mission is scope: bound and free variables, where a body ends, and renaming, because the exam's reduction questions depend on reading those correctly.
