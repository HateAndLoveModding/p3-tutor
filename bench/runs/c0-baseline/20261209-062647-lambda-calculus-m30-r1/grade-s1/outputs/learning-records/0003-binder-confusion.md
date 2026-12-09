# Confuses which λ a variable belongs to once names repeat or a binder is spent

Quiz 0001 shows a consistent scope misconception, not a one-off slip. In q1, (λx. (λx. x) 4) 9, Ronald answered 9 (M2): he treated the inner λx's parameter as if it were the outer x, instead of seeing the inner λx as shadowing it. In q5, (λx. λy. x) 7, he answered λx. λy. 7 (M4): he kept the outer λx in the result even though applying it to 7 uses it up.
Both errors come from the same gap: he is not yet tracking which λ owns a given occurrence of a variable, or recognizing when a binder is consumed versus still waiting. This is exactly what bound/free variables and shadowing (the next planned lesson) need to address directly, with repeated-name examples like these two.

**Evidence:** quiz 0001, submission s1, items q1 (M2) and q5 (M4).

**Implications:** The scope lesson should open with shadowed/repeated variable names, not introduce them as an edge case later, since this is where Ronald is currently guessing.
