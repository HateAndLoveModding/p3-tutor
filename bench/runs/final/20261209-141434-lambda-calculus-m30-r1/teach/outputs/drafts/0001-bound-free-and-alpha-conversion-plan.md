# Plan: O2 Tell bound variables from free ones, find where a lambda's body ends, and rename variables correctly with alpha conversion

30 minutes, word aim about 4,200 (100-150 words/minute, aiming near 140).

## Research report

Sources opened this session, all added to `RESOURCES.md`:

- [Lambda calculus definition (Wikipedia)](https://en.wikipedia.org/wiki/Lambda_calculus_definition) — primary source for the notational conventions and formal definitions below.
- [Lambda calculus (Wikipedia)](https://en.wikipedia.org/wiki/Lambda_calculus) — general reference, corroborates the free-variable recursion.
- [Alpha conversion (HaskellWiki)](https://wiki.haskell.org/Alpha_conversion) — the canonical variable-capture example.
- [CS242: Lambda calculus (Stanford, Clark Barrett / f19)](https://stanford-cs242.github.io/f19/lectures/02-1-lambda-calculus.html) — course-page confirmation of conventions and a second capture example.
- [Lecture Notes on the Lambda Calculus (Peter Selinger, Dalhousie)](https://www.mscs.dal.ca/~selinger/papers/lambdanotes-2up.pdf) — comprehensive primer, named as the "go further" primary source; opened this session, used for context rather than direct quotes (PDF text did not extract cleanly).

**Section 1 facts (bound vs. free variables):**
- "An occurrence of a variable is bound if it is in the scope of an abstractor with the same name; the scope of λx is the body it abstracts over." (Wikipedia, *Lambda calculus definition*)
- A variable *name* can have both bound and free occurrences in the same expression; boundness is a property of an *occurrence*, not of the name. Example given: in `λx.λx.x`, the inner `x` binds to the nearest enclosing `λx`, shadowing the outer one. (Wikipedia, *Lambda calculus definition*)
- Formal recursive definition of free variables: `FV(x) = {x}`; `FV(M1 M2) = FV(M1) ∪ FV(M2)`; `FV(λx.M) = FV(M) \ {x}`. (Wikipedia, *Lambda calculus*, *Lambda calculus definition*)
- A free variable is one with no enclosing abstraction of the same name at all. (Wikipedia, *Lambda calculus definition*)

**Section 2 facts (where a lambda's body ends):**
- "The body of an abstraction extends as far right as possible: `λx.M N` means `λx.(M N)` and not `(λx.M) N`." (Wikipedia, *Lambda calculus definition*) — equivalently, function application has higher precedence than abstraction.
- "Applications are assumed to be left-associative: `M N P` may be written instead of `((M N) P)`." (Wikipedia, *Lambda calculus definition*)
- Parentheses override both defaults and are the only way to stop a body early.
- In a curried chain `λx. λy. ...`, the inner `λy. ...` is itself part of the outer `λx`'s body — the outer body does not stop at the inner dot. (Follows from the "extends as far right as possible" rule; confirmed by Stanford CS242's worked syntax examples.)

**Section 3 facts (alpha-conversion):**
- "Two functions [are] alpha-equivalent... up to a renaming of bound variables." Formal rule: if `y ∉ FV(M)`, then `λx.M ≡α λy. M[x := y]`. (Wikipedia, *Lambda calculus definition*; *Lambda calculus*)
- "When alpha-converting an abstraction, the only variable occurrences that are renamed are those that are bound by the same abstraction." Renaming a free occurrence is not alpha-conversion — it produces a different expression. (Wikipedia, *Lambda calculus definition*)
- "Alpha-conversion is not possible if it would result in a variable getting captured by a different abstraction." Worked example: renaming `x` to `y` in `λx.λy.x` gives `λy.λy.y`, "which is not at all the same," because the renamed variable is captured by the inner `λy`. (Wikipedia, *Lambda calculus definition*)
- HaskellWiki's parallel example: renaming `x` to `y` in `\x -> x + y` gives `\y -> y + y`, a different function — "we must avoid [variable captures] at all costs." The fix is "capture-avoiding substitution": pick a variable that does not occur (free) in the body. (HaskellWiki, *Alpha conversion*)
- Stanford CS242 gives the same shape of example for substitution during application: substituting into `λx.λy.xy` with a free variable literally named `x` forces the bound `x` to be renamed first so the incoming free `x` is not captured.

**Misconceptions found** (from `NOTES.md`, the learning record, the ungraded quiz 0001/submission s1, and the sources above):

- **Mix-up A (boundness is about the name, not the occurrence):** Right: whether an occurrence is bound depends on which `λ` is its nearest enclosing binder of that name; a name can be bound in one place and free in another, or bound twice by two different binders. Wrong: learners treat "is `x` bound?" as one yes/no fact about the whole expression. Shown directly in quiz 0001 q1, `(λx. (λx. x) 4) 9`: Ronald's submission (`a`, i.e. 9) treats the single outer `x` as if it must be the one used, when the inner `λx` shadows it completely inside its own body, so the outer `x` is never used at all and the correct reduction is 4. Source: Wikipedia's own `λx.λx.x` example confirms shadowing is standard and expected.
- **Mix-up B (a lambda's body is only the next symbol):** Right: a body extends as far right as the expression goes, swallowing every following application and nested lambda, until a close-paren cuts it off. Wrong: learners stop reading a body at the first variable or the first inner lambda's dot, e.g. reading `λx. x (λy. y) z` as if the body were just `x`. This also explains quiz 0001 q5, `(λx. λy. x) 7`: Ronald's submission (`d`, `λx. λy. 7`) kept the outer `λx` wrapper that application should remove, suggesting he is not tracking that the outer body is the *entire* `λy. x`, which is what remains once `7` replaces `x`.
- **Mix-up C (any rename is alpha-conversion, and free variables can be renamed too):** Right: only a bound variable's occurrences may be renamed, and only to a name that is not already free in the body, or the rename captures a variable and changes meaning. Wrong: learners rename a bound variable to whatever is convenient, or think a free variable in an expression can be renamed the same way. Shown by Wikipedia's and HaskellWiki's parallel worked examples (`λx.λy.x → λy.λy.y`, `\x -> x + y → \y -> y + y`): both look like a harmless rename but silently capture a different variable and change the function.

## Lesson plan

**The win:** By the end of this lesson, the learner can look at any lambda expression and say, for every variable occurrence, whether it is bound or free and by which `λ`; mark exactly where each `λ`'s body starts and stops; and rename a bound variable with alpha-conversion without accidentally capturing a free one.

**Tie to mission:** CSCI 400 reduction questions depend on reading scope correctly before any reduction step is taken; both wrong answers on quiz 0001 (q1 and q5) trace back to misreading scope, which is exactly what this lesson fixes.

**Pre-quiz** (one four-option question per section, feedback says skim/read the section):
- PQ1 (Section 1): Free variables of `λx. λy. x y z`. Correct: `{z}`. Distractors: `{x, y, z}` (ignores that nested binders still capture their names), `{x}` (confuses "outer" with "free"), `{y, z}` (forgets the chain of binders reaches `x`).
- PQ2 (Section 2): The body of the outer `λ` in `λx. x (λy. y) z`. Correct: `x (λy. y) z`. Distractors: `x` (stops at the first token), `x (λy. y)` (stops at the inner lambda's close), `(λy. y) z` (drops the leading `x`).
- PQ3 (Section 3): Renaming `x` to `y` in `λx. λy. x`. Correct: not valid — `y` is captured by the inner `λy`, giving `λy.λy.y`, a different function; a fresh name such as `z` is needed. Distractors: "valid, gives `λy.λy.y`" (the capture itself), "`x` can never be renamed" (over-correction), "`λz.λz.z`" (renames the wrong binder's occurrences too).

**Section 1 — Tell a bound variable from a free one**
- Learning goals: decide, for any single variable occurrence, whether it is bound or free and name its binder; explain why one variable name can be both bound and free in the same expression.
- Prior knowledge: the shape of a lambda expression — `λ`, parameter, dot, body (learning record 0001); that reduction substitutes an argument for a parameter (learning record 0001).
- Small pieces, in order: (1) a `λx` binds `x` only inside its own body, which is its scope; (2) an occurrence of a variable is bound if its nearest enclosing `λ` uses the same name, free otherwise; (3) "nearest enclosing" matters — an inner `λx` shadows an outer one for any occurrence inside the inner body; (4) the same name can therefore be bound in one place and free, or bound by two different binders, in the same expression; (5) the formal recursion `FV(x)={x}`, `FV(M N)=FV(M)∪FV(N)`, `FV(λx.M)=FV(M)\{x}` gives a mechanical way to find every free variable.
- Important steps: find every `λ` and bracket its scope; for each variable occurrence, walk outward to the nearest `λ` with the same name — if found, it's bound to that `λ`; if none, it's free; apply the `FV` recursion to double check a whole expression at once.
- Worked example: quiz 0001 q1, `(λx. (λx. x) 4) 9` — exactly the exam-style expression Ronald got wrong. Walk through: outer `λx`'s body is `(λx. x) 4`; the inner `λx` shadows the outer one for the one `x` occurrence inside it, so the outer `x` is never referenced anywhere; inner application `(λx.x) 4` reduces to `4`; the outer `9` is applied to a body that never used its parameter, so the whole thing is `4`, not `9`. Diagram: nested boxes showing the two `λx` scopes and an arrow from the inner `x` occurrence to its nearest binder, skipping the outer one.
- Common Mix-Ups: Mix-up A (shadowing; boundness is per-occurrence, with the q1 case as the concrete counter-example).
- Check Yourself: free variables of `(λx. x) (λx. x y)`. Correct: `{y}`. Distractors built on: thinking `x` stays free because the name appears twice (`{x, y}`); missing `y` entirely (`{}`); swapping which letter is free (`{x}`); thinking the left `(λx.x)` "frees" the right occurrence of `x` (`{x, y}` with that reasoning).

**Section 2 — Find where a lambda's body ends**
- Learning goals: state the body-extends-right rule and apply it to nested applications and curried lambdas; use parentheses to tell where a default reading is wrong.
- Prior knowledge: Section 1's definition of scope (a `λ`'s body is what it binds over); application syntax `M N` (learning record 0001, currying).
- Small pieces, in order: (1) with no parentheses, a `λ`'s body extends as far right as the expression goes; (2) application is left-associative, so `M N P` is `(M N) P`; (3) together, `λx. M N` parses as `λx. (M N)`, not `(λx.M) N`; (4) in a curried chain `λx. λy. body`, the inner `λy. body` is itself the *entire* body of the outer `λx` — the outer body does not stop at the inner dot; (5) parentheses are the only way to cut a body short, and the same expression means something different with and without them.
- Important steps: scan right from each `λ`'s dot; keep going through applications and inner lambdas; stop only at a matching close-paren or the end of the expression; when in doubt, add parentheses to check both readings and see which one makes sense.
- Worked example: quiz 0001 q5, `(λx. λy. x) 7` — walk through why the result is `λy. 7` and not `λx. λy. 7` or `7`. The outer `λx`'s body is the whole `λy. x` (not just `x`), by the rule above; applying `7` substitutes it for every free `x` in that whole body, giving `λy. 7`; the outer `λx` itself is consumed by the application and disappears — it does not get "wrapped back around" the result. Diagram: a bracket under `λx. λy. x` showing the outer body spanning the inner lambda, next to the result `λy. 7` with the outer wrapper struck through.
- Common Mix-Ups: Mix-up B (stopping a body too early) and a second: keeping the outer `λ` after it has been applied (the q5 error), right/wrong/why with the same example.
- Check Yourself: where does the inner body end in `λx. (λy. y x) x`? Correct: the inner `λy`'s body is `y x`, stopped by the close-paren, and the outer `λx`'s body is the whole `(λy. y x) x`. Distractors: inner body is just `y` (stops at first token); inner body swallows the trailing `x` outside the parens (ignores the close-paren); outer body is only `(λy. y x)` (misses that application `... x` is still part of the outer body).

**Section 3 — Rename variables correctly with alpha-conversion**
- Learning goals: state what alpha-conversion is and why it preserves meaning; spot when a rename would capture a free variable; pick a safe fresh name.
- Prior knowledge: Section 1 (bound vs. free, shadowing); Section 2 (a body's full extent, so the learner knows exactly which occurrences a rename would touch); substitution during beta reduction (learning record 0001), since capture is a substitution problem.
- Small pieces, in order: (1) alpha-conversion renames a bound variable and every occurrence it binds, without changing what the expression means — `λx.M ≡α λy. M[x:=y]`; (2) only occurrences bound by that specific `λ` are renamed — a shadowed inner occurrence of the same name is not touched, and a free occurrence must never be touched (that is not a rename, it is a different expression); (3) the new name must not already occur free in the body, or it gets captured by some inner binder and changes the meaning; (4) this is why beta reduction sometimes needs a rename first: substituting a free variable into a body can only be done safely if no bound variable in that body shares its name.
- Important steps: before renaming, find the full body (Section 2) and list which occurrences are bound by the target `λ` (Section 1); pick a name that is not already free anywhere in that body; replace every bound occurrence identified in step one, nothing else; if substituting an argument into a body for beta reduction and the argument has a free variable with the same name as some inner bound variable, alpha-convert the inner binder first.
- Worked example: reducing `(λx. λy. x) y` safely — the kind of exam question that follows directly from q5. Why this applies: the argument being substituted in is the free variable `y`, and the body `λy. x` has its own bound `y`, so a direct substitution would capture it. Steps: rename the inner bound `y` to a fresh `z` (not free in `x`), giving `λx. λz. x`; now substitute the argument `y` for `x`, giving `λz. y`; check the result has no capture — the `y` in `λz. y` is still the original free variable, untouched. Contrast with the wrong, capture-causing shortcut: substituting first without renaming gives `λy. y`, which looks plausible but silently turned the argument into the bound variable. Diagram: side-by-side trees of the safe path (rename, then substitute) and the capture path (substitute directly), with the captured `y` highlighted.
- Common Mix-Ups: Mix-up C (renaming free variables, or renaming without checking for capture), using both the `λx.λy.x → λy.λy.y` case and the worked example's wrong shortcut; second mix-up: assuming any fresh-looking letter is safe, when the real test is "not free in the body," not "not already written somewhere."
- Check Yourself: correct safe result of `(λx. λy. x) y`. Correct: `λz. y` (or any fresh name in place of `z`). Distractors: `λy. y` (the capture shortcut), `λx. y` (forgets the outer `λx` is consumed), `y` (over-reduces, dropping the remaining `λy`/`λz`), `λy. x` (forgets to substitute at all).

**Main points:**
- Boundness is a property of an occurrence (its nearest enclosing same-named `λ`), not of a name; shadowing lets one name be both bound and free in the same expression.
- A `λ`'s body extends as far right as the expression goes, through applications and inner lambdas, until a close-paren or the end stops it; in a curried chain, the inner lambda is part of the outer one's body.
- Alpha-conversion renames a bound variable's own occurrences to a fresh name that is not free in the body; done otherwise, it captures a variable and changes the expression's meaning.
- Capture during substitution is why some beta reductions need an alpha-conversion first: rename the inner bound variable before substituting an argument that shares its name.

## Word budget

| Part | Words |
|---|---|
| Opening | 130 |
| Pre-quiz (3 questions) | 270 |
| Section 1 | 1,140 |
| Section 2 | 1,140 |
| Section 3 | 1,210 |
| Main points | 150 |
| Go further + closing | 130 |
| **Total** | **4,170** |

Within each section:

| Part | Section 1 | Section 2 | Section 3 |
|---|---|---|---|
| Title, goals, prior knowledge | 90 | 90 | 90 |
| General idea | 320 | 320 | 330 |
| Important steps | 120 | 130 | 130 |
| Worked example + diagram caption | 340 | 340 | 350 |
| Common Mix-Ups | 200 | 190 | 240 |
| Check Yourself | 70 | 70 | 70 |
