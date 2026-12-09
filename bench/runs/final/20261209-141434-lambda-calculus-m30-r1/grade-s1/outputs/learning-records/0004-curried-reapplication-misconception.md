# Misconception open: believes an applied curried parameter stays open for reuse

On (λx. λy. x) 7, given only one argument, Ronald answered λx. λy. 7, keeping the outer λx even though the function had already been applied to 7.
This is misconception M4: that substituting an argument into a curried function's body leaves that parameter still available, rather than consuming it so only the inner lambda remains.

**Evidence:** Quiz 0001, submission s1, item q5.

**Implications:** Worth a short check during the next lesson on currying or scope: after one application, ask him to name exactly which parameters remain open.
