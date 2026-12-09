# Lambda Calculus Resources

## Knowledge

- [Lambda calculus definition (Wikipedia)](https://en.wikipedia.org/wiki/Lambda_calculus_definition)
  Precise notational conventions (body extends as far right as possible, left-associative application) and the formal definitions of free variables and alpha-equivalence, with worked capture examples. Use for: bound/free variables, scope, alpha-conversion, variable capture.
- [Lambda calculus (Wikipedia)](https://en.wikipedia.org/wiki/Lambda_calculus)
  General overview and reduction rules; corroborates the free-variable recursion. Use for: a second check on any formal definition.
- [Lecture Notes on the Lambda Calculus, Peter Selinger (Dalhousie)](https://www.mscs.dal.ca/~selinger/papers/lambdanotes-2up.pdf)
  Comprehensive, widely cited primer covering syntax, scope, alpha/beta/eta conversion, and normal forms in full rigor. Use for: a deeper read after a lesson, or when a proof-level definition is needed.
- [CS242: Lambda calculus, Stanford (f19)](https://stanford-cs242.github.io/f19/lectures/02-1-lambda-calculus.html)
  Course-page treatment with the same conventions and a second worked capture example during substitution. Use for: a second worked example or a sanity check on a convention.
- [Alpha conversion (HaskellWiki)](https://wiki.haskell.org/Alpha_conversion)
  Short, concrete page built around one variable-capture example (`\x -> x + y`). Use for: the simplest capture example to show why renaming isn't always safe.

## Gaps

- No source yet specifically on translating `let` and `flet` expressions into lambda expressions (the mission's second success criterion). Search for this when that objective comes up.
