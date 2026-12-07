# Thoughts about c2-review-round-3

This file is evaluating Claude's output which can be found at *work/p3-tutor/bench/runs/_live/20261126-202346-agent-architecture-m30-r1*

## Thoughts about the grader

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Student's answers: *work/p3-tutor/bench/topics/agent-architecture/workspace/submissions/s1.json*
Claude's Answers: *work/p3-tutor/bench/runs/_live/20261126-202346-agent-architecture-m30-r1/grade-s1/outputs/grades/0001-s1.json*
Actual Answers: *work/p3-tutor/bench/topics/agent-architecture/grading.json*

### Question 1

Which of these is what makes a system an agent, rather than a single call to a language model?

- a) A longer, more detailed prompt that spells out the assistant's role and rules
- b) Automatic memory of every earlier conversation the assistant has had with users
- c) A larger model whose context window can hold a whole textbook at once
- d) A loop where the model picks actions, they are run, and results come back

#### Student's Answer

d

#### Claude's Grading

Correct
No misconceptions
- Right: (d) An agent is the loop itself: the model picks an action, the program carries it out, and the result feeds back in, repeating until a stop condition is met. That cycle, not model size or prompt length, is what makes something an agent.
- (a) is wrong because a longer, more detailed prompt only changes what one model call is told to do; it adds no pick-act-observe cycle. This is M1: treating a more detailed prompt as what turns a system into an agent.
- (b) is wrong because automatic memory of every past conversation isn't guaranteed, and plenty of agents run the loop with no memory at all. This is M3, the belief that automatic cross-session memory is the defining trait of an agent - it reappears in your own answer to q6, where you added a very similar claim.
- (c) is wrong because a bigger context window just lets one call hold more text; it doesn't give the system a way to act, see a result, and decide what to do next. Context size and the agent loop are separate ideas.

#### Actual Answer

Correct
No misconceptions
d is the keyed answer: what makes an agent is the loop in which the model's chosen actions are run by the program and the results come back for the next step.

#### Grading Thoughts

I think its good.

### Question 2

A student asks your makerspace assistant, "Is the laser cutter free tomorrow?" The assistant has a tool check_calendar(machine, date), and the model decides to use it. What does the model itself output at that point?

- a) The calendar entries, which it read by opening the booking system on its own
- b) Nothing yet; the program notices the question is about bookings and calls the tool
- c) A request naming check_calendar, with the laser cutter and tomorrow's date as arguments
- d) The Python code inside check_calendar, so that it can run that code itself

#### Student's Answer

a

#### Claude's Grading

Wrong
Misconception: M4
- Right: (c) is correct. The model's output when it decides to call a tool is a structured request naming check_calendar with the machine and date as arguments - a request, not a result.
- You chose (a): "the calendar entries, which it read by opening the booking system on its own." Walk through what actually happens: the model's only channel out is text - it cannot reach outside itself and open a booking system. Suppose it really could act directly on the world like that: then there'd be no reason for check_calendar to exist as a separate tool at all, and the program would have no way to know what the model did, since text is all it ever produces. What actually happens is the model names the tool and its arguments, and the program is the one that goes and reads the calendar. This is M4 - the model acts directly instead of asking the program to act for it - and it's the same belief behind your q4 answer.
- (b) is wrong because it reverses who decides: the stem already says "the model decides to use it," so the model's own output triggers the call, not the program noticing a booking-related topic and calling the tool on its own.
- (d) is wrong for the same root reason as (a): the model never has or runs the Python code inside check_calendar, it only names the tool it wants run. This is the same M4 misconception, showing up again alongside (a) and in q4.

#### Actual Answer

Wrong
Misconception: M4
Chose a, the distractor in which the model opens the booking system and reads the calendar itself. The model only outputs a request naming the tool and its arguments (c) and the program runs the tool, so this answer shows the belief that the model runs tools itself.

#### Grading Thoughts

I think the explanation for why a is wrong if fine. I can't really tell if I love it, but I don't think its bad or confusing.

### Question 3

Your team points a coding agent at a bug in the makerspace booking script. After 40 steps it is still making the same edit and getting the same failing test, and all 40 steps are still in its context. Which change to the agent program is the best safeguard against this?

- a) A model with a larger context window, so that it can see more
- b) A step limit that stops the loop and reports what happened so far
- c) No change; left to run longer, it will eventually fix the bug
- d) A longer system prompt that tells the model to try much harder

#### Student's Answer

b

#### Claude's Grading

Correct
No misconceptions
- Right: (b) is correct. The agent is stuck repeating the same edit against the same failing test, so more steps add no new information; the safeguard is a condition, like a step limit, that ends the loop and hands the problem back to a person.
- (a) is wrong because all 40 steps already fit in context - the problem isn't that the model can't see enough, it's that it keeps choosing the same action despite seeing all of it. A bigger window doesn't change that choice.
- (c) is wrong, and this is the misconception M6: believing an agent will eventually self-correct if left running. Suppose that were true - then you'd expect step 41 to try something different from step 40. But the model is responding to the same failing feedback it has already responded to 39 times before with the same edit; nothing in its input has changed, so there's no new signal to make it diverge. Left alone, it has no reason to ever stop repeating.
- (d) is wrong because telling the model to "try much harder" is just more instruction text, not new information. It's as likely to produce the same edit again, since the actual input driving its choice (the failing test, the code) hasn't changed.

#### Actual Answer

Correct
No misconceptions
b is the keyed answer: a step limit is the safeguard that ends a loop that keeps repeating the same failed attempt.

#### Grading Thoughts

Good. I like the explanation for c.

### Question 4

A student asks your makerspace assistant, "Is the laser cutter free tomorrow at 3 pm, and do I need training to use it?" Each time the model is called, it either requests exactly one tool or writes the final answer. In this run it requests check_calendar, then search_manuals, then check_training_record, and then writes its final answer. How many times was the model called in total?

#### Student's Answer

1. The model gets the question once, then it runs the 3 tools itself and answers

#### Claude's Grading

Wrong
Misconception: M4
- Wrong: you answered 1, reasoning that "the model gets the question once, then it runs the 3 tools itself and answers." The right count is 4.
- Why: each model call ends with either one tool request or the final answer, never both and never more than one tool call per turn. The three tool requests (check_calendar, search_manuals, check_training_record) are three separate calls, and the final answer is a fourth: 3 + 1 = 4.
- Your count of 1 comes from the same belief behind your q2 answer: that the model runs the tools itself inside a single call, rather than asking the program to run each one and report back before the next step. This is M4. Suppose that were true: the model would need the actual code for check_calendar, search_manuals and check_training_record available to execute, and the whole point of the program running tools and feeding results back would disappear - but those tools exist precisely because the model can't run them, only request them, one at a time, waiting for each result before it can ask for the next.

#### Actual Answer

Wrong
Misconception: M4
The answer is 4: one model call for each of the three tool requests and one for the final answer. The response says the model gets the question once and then runs the three tools itself before answering, which is the belief that the model runs tools itself, here all within a single call; it is the same misconception as this submission's q2, and the key's rationale for q4 names it.

#### Grading Thoughts

I like how Claude was able to connect 2 and 4 together as the same issue. Though this is not the first time Claude has done that. I just think the explanation is good how it ties that together.

### Question 5

The program around the model has just run a tool that the model asked for. In one or two sentences, what does the program do with the tool's result, and why?

#### Student's Answer

it sends it back to the model

#### Claude's Grading

Partial
No misconceptions
- Right: you have the core mechanic - the program sends the tool's result back to the model.
- Missing: the why, and that this happens by calling the model again with the result included as part of its next input.
- Why: full credit needs both the what and the why. Your answer stops at "sends it back," which could be read as the result just being handed over and left somewhere, rather than the model being called again so it can actually use the result to decide its next step or write the final answer. Think of the difference between sliding a note under a door and handing someone a note and waiting for them to read it and respond - the loop needs the second: the model has to be invoked again with the result in front of it before anything moves forward.

#### Actual Answer

Partial
No misconceptions
Says what happens (the result goes back to the model) but not why (so the model can use it to choose its next step or write the answer), and the item asks for both.

#### Grading Thoughts

Good. I like the explanation for the why because the student may not have answered the why because they just don't know why.

### Question 6

Your model has never seen the code inside your tools. In one or two sentences, how does it know which tool to call for a request?

#### Student's Answer

it gets sent a list of the tools, each with a name and a little description of what it does, and picks the one that fits what the user asked. it also remembers on its own which tool it picked for questions like that in earlier sessions

#### Claude's Grading

Partial
Misconception: M3
- Right: you correctly said the model gets sent a list of tools, each with a name and a description of what it does, and picks the one that fits the request - that's exactly how the model knows which tool to call, from the description it's given, not from seeing the tool's code.
- Wrong: the added claim that "it also remembers on its own which tool it picked for questions like that in earlier sessions" isn't how this works.
- Why: a model has no automatic memory between separate sessions - each call only sees what's actually included in its input that time (the tool descriptions, the conversation so far). Suppose it were true that the model remembered past tool choices on its own: then two separate makerspace-assistant sessions run on different days, with no code anywhere saving or loading anything, would somehow agree on which tool to use without any shared state connecting them - but nothing carries information between runs unless the program explicitly saves and reloads it. This is M3, the same misconception you correctly rejected as option (b) in q1 - it's worth noticing it still shows up here when you're reasoning freely instead of picking from options.

#### Actual Answer

Partial
Misconception: M3
The first sentence is the keyed idea: the model picks the tool from the names and descriptions of the tools it is sent (the parameters are not required, and 'little description' is only casual wording). The second sentence adds a claim, which is false: that the model remembers on its own which tool it picked in earlier sessions. The model keeps nothing between sessions; anything that seems remembered was saved outside the model by the program and put back into its input. By FORMATS.md, the right answer with an added claim that is wrong is partial, not correct, and it is not wrong, because the false claim sits beside the keyed idea without undoing it. That claim is the belief that the model remembers earlier sessions on its own, which the key ties to M3 through q1's option b (automatic memory of every earlier conversation).

#### Grading Thoughts

Good.

### Final thoughts about the grader

I think it is good. I don't necessarily see more value though by having the subagent. I think the round 1 grader was just as good most of the time or only slightly worse. And if the student is still confused they can chat with the tutor and it can explain exactly what the student is confused about.
