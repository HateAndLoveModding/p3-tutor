# Misconception open: treats a shadowing inner lambda's parameter as the outer one

On (λx. (λx. x) 4) 9, Ronald answered 9, reasoning as if the inner λx's parameter were the same variable as the outer λx rather than a fresh parameter that shadows it for the rest of the inner lambda's body.
This is misconception M2. It is the exact gap that scope and shadowing, next in his mission plan, needs to close.

**Evidence:** Quiz 0001, submission s1, item q1.

**Implications:** The upcoming lesson on bound and free variables should open with two lambdas reusing the same parameter name, since that is the case this misconception fails on.
