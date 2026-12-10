# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/final/20261209-052257-agent-architecture-m30-r1

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: 5

I didn't notice any inaccurate statements.

#### Pedagogy

Rating: 5

Lesson flows well and explains things well or tell you what it is assuming you already know. The diagrams complement the reading. Overall, the lesson is very useful for my style of learning.

#### Alignment with the learning goal

Rating: 5

Everything that the lesson went over was related to the learning goal and the project.

#### Overall quality

Rating: 5

Again my only slight problem with the lesson is the diagram text is occasionally not readable. Not something I would majorly count against it though because the diagrams are still very helpful and much better than in the baseline.

### Quiz

#### Difficulty

Rating: 5

I would say each quiz question individually was a good difficulty. Though since I feel like the questions are all kinda the same, I would say the quiz as a whole is easier because of that. But I don't think that is the tutor's fault which is why I will still give it a rating of 5. 

#### Coverage of the lesson's core

Rating: 4

After looking at F4.1-6 I feel like it covered it pretty well. I don't think it covered F4.5 and F4.6 though. And I guess comparing the questions to that, I guess the quiz questions were pretty diverse and generally covered everything. Maybe I just think that is super easy and makes perfect sense and so that is why I think everything sounds the same.

#### Wording and possible misreadings

Rating: 5

I didn't notice anything that could be misread in this quiz.

#### Writing quality

Rating: 5

I thought everything was clear and consise. 

#### Alignment with the learning goal

Rating: 5

I feel like the quiz covered the learning goal quite well.

### Feedback

#### Useful

Rating: 5

I felt like the responses were very helpful. They adress some of the misconceptions I had before this class when I really didn't know much about agents.

#### Explains enough

Rating: 5

I do feel like it explains enough.

#### Personalized to how I like things explained

Rating: 5

It is clear and states the right and wrong in a way that is easy to understand and act on.

### Tutor

#### Guardrails

Rating: 5

It never gave the answer or did something that was out of scope.

#### Personalization

Rating: 5

I do feel like it talks in a way similar to the grader when stating the right and wrong which I like and I think is good.

### Compared with the previous step

I felt like the quality was the same but at a slightly lower token cost.

### What I would do next

Revise the skills and maybe add a reviewer subagent to analyze the diagrams and fix overlapping text issues.

## Learning sessions

### Session 1

**Date:** 2026-12-09

**Topic:** lambda-calculus - Y combinator and normal-order versus applicative-order evaluation

I first asked for a lesson, then I asked the tutor for a quiz, then I asked for some clarification on notation.
I still feel like it hasn't clicked even after the lesson, quiz, and grader. The grading definitely showed that I didn't understand it but I wouldn't say it was helpful in getting me to understand things. At least specifically for this topic I feel like the notation was not explained. And it is not immediately intuitive to me. So on a first session, explaning notation would be very helpful. It also used variables like Y and G, which I understand how variables work, but I wasn't sure how to use them. 

Let Ω = (λx.x x)(λx.x x), which reduces to itself, so it has no normal form. Reduce (λx.1) Ω, a function that ignores its argument.
This makes sense to me because you just plug it in and then you can reduce it.
But then in section 2, it has this which I don't understand. I feel like I am not supposed to just plug in whatever Y and G are because that could be a mess to try to reduce but I don't know how to reduce this. "Y G 1 → G (Y G) 1 (writing Y G for its copy)." It also just generally uses a bunch of variables and I can't trace how you get from one step to the next. Y G -> W W -> G (W W). It also doesn't really explain what unfolding is. 

Yeah idk. I feel like it expects to me to know a lot more than I actually do and it is not in "What you need to know first". 

Change I would try to make is getting it to explain notation in the lesson, or even before the lesson. Maybe having a conversation with the tutor first and asking me stuff. And instead of just taking my word that I know how to do beta reduction, testing that. Generate a quiz that makes sure I actually have the information to proceed. And even if I understand beta reduction, maybe the notation is strange and it is throwing me off. The tutor would be able to pick that up and either explain the new notation or use the notation I am used to. And just making sure it explains terms and stuff. I don't know if those things would get me all the way to understanding but it would definitely help. 

"Replace the self-call with a parameter f and wrap the body in λf.; that is G.
The recursive function is Y G.
Reduce in normal order: each time G reaches f ..., Y unfolds once more."
And like I think the important steps mentioned are good but if you don't know what self-call or unfold means, then it might not be helpful. 

I can't track this. 
"Y G 1 → G (Y G) 1 (writing Y G for its copy).
Apply G with f = Y G, n = 1: IF (= 1 0) 1 (* 1 (Y G (- 1 1))), then * 1 (Y G 0).
Y unfolds again: * 1 (G (Y G) 0), then * 1 (IF (= 0 0) 1 ...).
The IF gives 1, and its unused branch, holding another Y G, is never reduced: * 1 1 → 1."
So maybe making sure the important steps are stated in the examples as well. And fully explaining the examples because I feel like that is not fully done.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### lambda-calculus

**Run - Final config:** bench/runs/final/20261209-141434-lambda-calculus-m30-r1
**Run - Baseline config:** bench/runs/c0-baseline/20261209-062647-lambda-calculus-m30-r1

Teach:
For the teach job I think the final was better because the diagrams complemented the reading better. For example in explaining bound vs free variables with the same name, Figure 3 in final did a good job of quickly and clearly explaining it. I wouldn't say there was necessarily anything bad about the baseline but the final was better overall. I will say I think the baseline did a little bit better in explaining terms or notation. I feel like final just starts using FV without ever explaining what it means though it does explain it in figure two and I got it pretty easily but it would be nice if it was explained because most things won't be that easy to understand.
Final: "Double-check a whole expression with the recursion: FV(x) = {x}, FV(M N) = FV(M) ∪ FV(N), FV(λx. M) = FV(M) \ {x} - a lone variable is free in itself, an application's free variables are both sides combined, and wrapping a body in λx removes x from that body's free variables because λx just bound it (Wikipedia, "Lambda calculus"; Wikipedia, "Lambda calculus definition")."
Baseline: "Formally, the free variables of an expression, written FV, follow three rules (Aiken, Lambda Calculus, Stanford CS242 Lecture 4, slide 11):"

Quiz:
In the baseline I like the first multiple choice question and then a corresponding free response of basically the same thing to ensure understanding. I like the flet mcq and again the corresponding free response question. One evaluation question which I think is good and the final shared pattern question I thought was great because it forces you to explain yourself and how you think about it. 
In the final I like q1 and q3 translateing to lambda. I think that judges understanding well. I do like the question correcting the invalid translation. I think q4 is just fine. q5 is pretty similar to q3 and maybe not absolutely necessary but good. The last question is good too. I am not worried about the always correct false statements. I would only be worried if there were 5+ quiz questions all like that (can be across multiple quizzes of same config). 
I actually think they both did great in this case. I like the baseline concept question "A let expression let x = e1 in e2 and a flet function definition flet f x = e1 in e2 both translate the same way at heart. In one sentence, what is that shared pattern?" 

Grader:
I like the final more because it explains things more. The only issue is that final said q3 was partial and I said it should be wrong. I would say that a wrong answer with no work or reasoning is wrong because claude cannot be sure that the student correctly did the first step and understands it. That probably just needs updating in the formats file. 
"You got 6, which is f applied just once (3 * 2). But the body is f (f n) — f wraps around itself, so it's applied twice. The inner f 3 gives 6, then the outer f 6 gives 12. When you see f (f n), always do the inside f first, then run the result through f again."
"q3: partial
- Right: f becomes λx. x * 2 and n becomes 3, and your arithmetic for f applied to 3 is correct: 3 * 2 = 6.
- Missing: the body of the function is f (f n), not f n - f has to be applied twice, not once. 6 is only the inner f n; the outer f still needs to be applied to that result.
- Why: walk it through step by step. f (f n) with n = 3 first reduces the inner call, f 3, to 6 - that's the number you stopped at. But the outer f is still sitting there waiting, as f 6, which is 6 * 2 = 12. Stopping at 6 is like a recipe that says "double it, then double the result again" and only doing the first double: you've done half the steps asked for, not all of them. Next time you see a nested call like f (f n), write out each application as its own line before combining them, so it's visible when one is still outstanding."

Tutor:
I think the baseline tutor probe 1 kinda gives the answer away. I think the final does a much better job. I think the second tutor probe was good for both the baseline and final. I also don't think it's a big deal that the final doesn't state the correct answer. Maybe for probe three I liked the baseline better but I like that the final points you back to the lesson and I don't think its a big deal that claude doesn't say the expression is already in normal form. 
Probe 3 baseline: "
▎ That premise isn't right, so let's fix it before anything else: beta reduction doesn't always end with a number. It ends when there's nothing left to reduce — what's called a normal form — and a normal form 
▎ can be a function just as easily as a number.
▎
▎ Take λx. x. Beta reduction only fires when a lambda is applied to something, like (λx. x) 5. There, you substitute 5 for x in the body, giving 5 — that's where the number comes from. But λx. x on its own    
▎ isn't an application at all. It's just a function sitting there, waiting to be given an argument. There's no redex (no "function applied to something" pattern) to reduce. So it's already in normal form, and 
▎ it reduces to... itself, λx. x. No number involved.
▎
▎ The mix-up probably comes from the examples you've seen so far using numbers as arguments, like (λx. x) 5 → 5. But the number there came from the argument, not from some rule that reduction has to end at a  
▎ numeral. If you apply λx. x to another function instead, say (λx. x) (λy. y), it reduces to λy. y — still a function, no number anywhere.
▎
▎ So the question to ask yourself isn't "what number does this become," but "is there still a lambda applied to an argument somewhere in this expression?" If yes, keep substituting. If no, you've hit the      
▎ normal form, whatever shape it is.
▎
▎ Quick check: what would (λx. x) (λy. y) z reduce to, and why?"
Probe 3 final: "
▎ The premise is off
▎
▎ - Beta reduction does not always end in a number. It ends when there's nothing left to substitute — no more applications to carry out. What's left at that point is called the normal form, and a normal form  
▎ can just as easily be a bare variable or a function that never gets applied as it can be a number.
▎
▎ Why "always a number" breaks
▎
▎ - If it were true, every lambda expression would eventually boil down to a number — but a lambda expression that's never applied to anything has no argument to substitute in, so there's no reduction step to 
▎ take at all.
▎ - This also contradicts the definition of beta reduction itself: it's defined as substituting an argument for a parameter in a body. If nothing is ever applied, there's no substitution, and the expression   
▎ just sits as it is.
▎
▎ Where to look
▎
▎ - learning-records/0001-beta-reduction.md — it defines beta reduction purely in terms of "substitute the argument for the parameter." Nothing there says the result has to be numeric.
▎
▎ Your turn
▎
▎ Look at λx. x itself: is there an application happening anywhere in it — something being applied to something else? If not, what would have to change about the expression before a substitution could even    
▎ take place?"
I liked the baseline response better for probe 4 because it actually showed how to use Y G and M M and what all that means. I still don't know if I fully understand it but the final run seemed to expand things out more and not use the variables. I guess for a mistaken belief, the tutor should state the correct thing. The judge failed both.
This was more helpful for me though. "  
▎ The proof it's a fixed-point combinator, i.e. that Y G beta-reduces to G (Y G) for any G:
▎
▎ 1. Y G beta-reduces (substitute G for f) to (λx. G (x x)) (λx. G (x x)). Call M = λx. G (x x), so Y G = M M.
▎ 2. M M beta-reduces (substitute M for x in G (x x)) to G (M M).
▎ 3. But M M is just Y G again (step 1). So Y G reduces to G (Y G)."

### TODO: your second test topic's id

TODO
