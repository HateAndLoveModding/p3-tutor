# Plan: O1 Use the Y combinator to write recursion in the lambda calculus, and tell normal-order from applicative-order evaluation, including why Y needs normal order and how the Z combinator fixes that

15 minutes (default; no length asked). Word aim: about 2,100 visible words (range 1,500 to 2,250).

Learner: already knows beta reduction, free and bound variables, and let translation (`let x = e1 in e2` is `(λx.e2) e1`). No MISSION.md exists, so worked examples use everyday programming (Python, JavaScript, Haskell), where the learner will meet these ideas.

## Research report

### Section 1: Normal order versus applicative order

- A redex is a subterm of the form `(λx.M) N`; a term with no redex is in normal form. Source: Columbia COMS W3261 L24 (Aho), https://cs.columbia.edu/~aho/cs3261/Lectures/L24-Lambda_Calculus_II.html
- Normal order reduces the leftmost outermost redex at each step; an outermost redex is one not contained in any other redex. Applicative order reduces the leftmost innermost redex, so arguments are reduced before the function is applied. Sources: Aho L24; Wikipedia "Reduction strategy", https://en.wikipedia.org/wiki/Reduction_strategy
- Normal order is normalizing: if a term has a normal form, normal order reaches it (standardization theorem / Church-Rosser II). Applicative order can loop even when a normal form exists. Sources: Aho L24; Wikipedia "Reduction strategy".
- Church-Rosser I (confluence): a term cannot reduce to two different normal forms, so whenever two strategies both finish, they give the same answer. Source: Aho L24.
- Example: `(λx.1)((λx.x x)(λx.x x))`; normal order gives `1`, applicative order loops on Ω. Source: Aho L24.
- Call by name and call by value are the weak versions: they never reduce inside a lambda body. Applicative order is strong (reduces under λ); call by value is its weak counterpart and is what strict languages (Python, JavaScript, Scheme) do. Call by need is call by name with sharing, which models Haskell's lazy evaluation. Source: Wikipedia "Reduction strategy".

Misconceptions:
- M1 "Different strategies can give different answers." Right: by confluence, if both finish, the normal form is the same. Wrong: the choice changes the value. Why: the only thing the strategy changes is whether (and how fast) you reach the normal form. Case: `(λx.1) Ω` gives 1 or nothing, never 2. Source: Aho L24.
- M2 "Applicative order is always at least as good because it evaluates each argument once." Right: applicative avoids re-evaluating a duplicated argument, but it can loop where normal order finishes; normal order may evaluate a duplicated argument twice. Case: `(λx.x+x)(2*3)` costs normal order one extra multiplication; `(λx.1) Ω` costs applicative order everything. Source: Wikipedia "Reduction strategy".

### Section 2: The Y combinator

- Lambda terms have no names, so a function cannot call itself by name; `let fac = ... fac ...` translates to `(λfac. body) (... fac ...)`, where the inner `fac` is free, not bound. Recursion is written as a fixed point instead. Source: Aho L24.
- Abstract the self-reference: `G = λf.λn. IF (= n 0) 1 (* n (f (- n 1)))`. The factorial FAC satisfies `FAC = G FAC`, so FAC is a fixed point of G. Source: Aho L24.
- `Y = λf.(λx.f (x x))(λx.f (x x))`, and `FAC = Y G`. Source: Aho L24; Wikipedia "Fixed-point combinator", https://en.wikipedia.org/wiki/Fixed-point_combinator
- `Y G → (λx.G(x x))(λx.G(x x)) → G((λx.G(x x))(λx.G(x x)))`, and the argument here is what `Y G` reduced to after one step, so `Y G` and `G (Y G)` are beta-equivalent. They reduce to a common term; `Y G` does not literally reduce to the text `G (Y G)`. Sources: Aho L24; Wikipedia "Fixed-point combinator".
- Normal-order trace of `Y G 1` reaches `1`: `Y G 1 → G (Y G) 1 → IF (= 1 0) 1 (* 1 (Y G 0)) → * 1 (Y G 0) → * 1 (G (Y G) 0) → * 1 1 → 1`. Source: Aho L24.

Misconceptions:
- M3 "Y G reduces to exactly `G (Y G)`." Right: it reduces to `G((λx.G(x x))(λx.G(x x)))`, which is what `Y G` itself becomes after one step. Wrong: the literal text `Y G` reappears. Why: Y has been beta-reduced away; the copy of the self-application stands in for it. Source: Wikipedia "Fixed-point combinator".
- M4 "Y makes the function call itself by name." Right: G receives a copy of the self-applying term as its parameter `f`, and calling `f` rebuilds `G (...)` on demand. Wrong: there is a hidden name. Why: every variable in `Y G` is bound; self-application `x x` does the copying. Source: Aho L24.

### Section 3: Y under applicative order, and the Z combinator

- Under applicative order (and call by value), `Y G → G(W W)` with `W = λx.G(x x)`: the argument `W W` is a redex and is reduced before G is applied, giving `G(G(W W))`, then `G(G(G(W W)))`, forever; G's base case is never tested. In strict languages Y loops until stack overflow. Source: Wikipedia "Fixed-point combinator".
- `Z = λf.(λx.f(λv.x x v))(λx.f(λv.x x v))`, an eta-expansion of Y. `λv.x x v` is a lambda, which call by value treats as finished, so `x x` is only reduced when `v` is supplied, that is, when G actually calls `f`. `Z G v = G (Z G) v`. Source: Wikipedia "Fixed-point combinator".
- Eta-expansion: `M` and `λv.M v` behave the same when applied to an argument (v not free in M). Source: Wikipedia "Fixed-point combinator" (Z described as eta-expansion of Y).
- Z relies on not reducing under λ, so it fits call by value, not strong applicative order. Source: Wikipedia "Reduction strategy" (strong vs weak).
- Strict languages' `if` evaluates only one branch; that is what stops the recursion at the base case. Haskell is lazy, so its `fix` can be written directly as `fix f = let x = f x in x`, and `fix (\rec n -> if n <= 1 then 1 else n * rec (n-1)) 5` gives 120. Source: Wikibooks "Haskell/Fix and recursion", https://en.wikibooks.org/wiki/Haskell/Fix_and_recursion

Misconceptions:
- M5 "The base case stops Y's loop in a strict language." Right: the loop happens while building the argument of G, before G runs, so `n = 0` is never tested. Source: Wikipedia "Fixed-point combinator".
- M6 "Z computes something different from Y." Right: Z is Y with one eta-expansion; applied to the same G and n, they give the same result wherever both finish. The only change is when `x x` gets reduced. Source: Wikipedia "Fixed-point combinator".

## Lesson plan

Win: By the end you can trace a recursive function built with Y under normal order, say why the same term loops under applicative order, and write the Z combinator that works in a strict language like Python.

Pre-quiz (different from Check Yourself):
1. (S1) `(λx.y)((λz.z z)(λz.z z))` under applicative order: (a) reduces to y; (b) loops forever [correct]; (c) reduces to `(λz.z z)`; (d) stuck, no redex.
2. (S2) What does `Y G` reduce to after two beta steps? (a) `G` alone; (b) `G((λx.G(x x))(λx.G(x x)))` [correct]; (c) the literal text `G (Y G)`; (d) `(λx.G(x x))` alone.
3. (S3) Why does Python's `Y = lambda f: (lambda x: f(x(x)))(lambda x: f(x(x)))` crash with RecursionError for factorial? (a) the base case is wrong; (b) Python evaluates `x(x)` before calling f, endlessly [correct]; (c) Python forbids self-application; (d) the integers overflow.

Sections:
1. Normal order versus applicative order. Goals: pick the next redex under each strategy; predict when the two differ. Steps: find redexes; outermost vs innermost; leftmost; repeat. Worked example: `(λx.1)((λx.x x)(λx.x x))` traced both ways, then `if` in Python as the everyday place where a language uses non-strict evaluation; plus `(λx.x+x)(2*3)` cost comparison. Figure: two reduction traces side by side. Mix-ups M1, M2. Check Yourself: given `(λx.λy.y)((λz.z z)(λz.z z))` which statement is right (6 options).
2. The Y combinator. Goals: turn a recursive definition into G; show Y G is a fixed point; trace Y G 1. Steps: write the recursive definition; replace self-call with parameter f; apply Y; reduce in normal order. Worked example: factorial of 1 traced in normal order. Figure: the unfolding Y G → G(W W) → ... and trace. Mix-ups M3, M4. Check Yourself: G for sum-to-n, which is correct (5 options).
3. Applicative order breaks Y; Z fixes it. Goals: explain where Y loops under call by value; write Z and say why it stops. Steps: reduce Y G under CBV; see the argument is a redex; wrap in λv; check that G gets a value. Worked example: Python factorial with Y (RecursionError) and with Z (returns 120 for 5). Figure: Y's growing chain vs Z's stop at a lambda. Mix-ups M5, M6, plus strong vs weak note. Check Yourself: why Z works (5 options).

Main points: 6 bullets.

## Word budget

| Part | Words |
|---|---|
| Opening | 90 |
| Pre-quiz | 170 |
| Section 1 | 560 |
| Section 2 | 580 |
| Section 3 | 560 |
| Main points | 110 |
| Go further and closing | 90 |
| Total | 2,160 |

Per section: title, goals, prior 60; general idea 180; steps 60; worked example with caption 150; Mix-Ups 80; Check Yourself 50.
