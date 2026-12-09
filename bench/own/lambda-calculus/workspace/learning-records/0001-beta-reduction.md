# Beta reduction applies a function by substituting its argument into the body

Ronald can reduce a small lambda expression by beta reduction: he substitutes the argument for the parameter in the body, and for a curried function he applies the arguments one at a time, left to right.
This is the floor for what comes next, because scope, renaming and translating let and flet all come down to substituting correctly.

**Evidence:** In the session he worked (λx. x + 1) 3 to 4 and (λx. λy. x * y) 2 5 to 10, saying at each step which variable was being replaced.

**Implications:** Every example so far used distinct variable names, so he has not yet met two lambdas binding the same name, free variables, or renaming.
