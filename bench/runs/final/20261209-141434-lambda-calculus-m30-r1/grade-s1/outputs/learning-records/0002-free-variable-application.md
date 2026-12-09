# Can reduce to a free-variable application and recognize it as normal form

Ronald correctly reduced (λx. λy. y x) a b to b a, substituting a for x and then b for y in the right order, and his stated reasoning named each substitution correctly.
This goes a step past learning record 0001: the result is an application of two free variables, not a number, and it is already a normal form because neither a nor b is a lambda there is anything left to apply.

**Evidence:** Quiz 0001, submission s1, item q4.
