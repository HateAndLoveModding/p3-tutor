# Notes

## What Ronald knows
- Some OCaml from class: let expressions, writing and calling functions, and functions that take more than one argument.
- What a lambda expression looks like: a λ, a parameter, a dot, and a body (learning record 0001).
- Beta reduction on small expressions: applying a function by substituting the argument for the parameter in its body, one argument at a time for a curried function (learning record 0001).

## What Ronald does not know yet
- Has not yet translated let or flet expressions into lambda expressions (next in the mission).
- Still unsure of himself on anything longer than a step or two, and tends to guess rather than work it through — this is exactly what objective O2 (bound/free, scope, alpha conversion) targets, since O1's examples never reused a variable name.
- Taught O2 (lesson 0001, quiz 0002) on 2026-12-08, but not yet graded on it, so his actual grasp of bound/free, scope, and alpha conversion is still unconfirmed.

## Working notes
- Quiz 0001 (beta reduction and currying, objective O1) was taken once, `submissions/s1.json`, right after the first session. It has not been graded yet.
- 2026-12-08: taught objective O2 as a 30-minute lesson (`lessons/0001-bound-free-variables-alpha-conversion.html`), with quiz `quizzes/0002.json` and key `keys/0002.json` ready, and a cheat sheet at `cheatsheets/0001-bound-free-scope-alpha-conversion.html`. Primary source: Aiken, Stanford CS242 Lecture 4 (see `RESOURCES.md`).
- Misconception ids in use in this workspace: `M2` (conflates a shadowed, inner-bound variable with an outer one of the same name — first named in key 0001, reused in key 0002), `M4` (substitutes but keeps an extra, already-applied λ — key 0001), `M5` (assumes a nested-looking expression has no free variables and misses one — key 0002), `M6` (treats any closing parenthesis as ending the enclosing λ's body, even one already matched earlier — key 0002), `M7` (alpha-converts to a name that's already free in the body, causing capture — key 0002), `M9` (renames the free variable instead of the bound one when asked to alpha-convert — key 0002), `M10` (renames a λ's declared parameter but leaves the body's matching occurrences unchanged — key 0002). Reuse these ids in future keys rather than minting new ones for the same errors.
- Next in the mission after O2 is confirmed: translating `let` and `flet` expressions into lambda terms.
