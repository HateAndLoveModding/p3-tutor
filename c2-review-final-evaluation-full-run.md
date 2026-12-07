# Thoughts about c2-review

This file is evaluating Claude's output which can be found at *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1*

## Thoughts about the lesson

Lesson can be found at *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/teach/outputs/lessons/0001-context-and-memory-in-an-agent.html*

### My thoughts

I felt like the writing was good but basically the same as c1-skills snapshot. I didn't like the diagrams on this one in partiular. I also have not given claude any feedback on what I actually want (which I will not be doing because I have no time). Structure was still very good.

## Thoughts about the quiz

I answered the questions before looking at the answer key.

Quiz Questions: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/quiz/outputs/quizzes/0002.json*
Claude's Answers: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/quiz/outputs/keys/0002.json*

### Question 1

Two parts of the makerspace assistant both call the language model more than once while handling a single request. Your teammate says that settles it: "they must both be the same kind of thing, workflow or agent, since they both lean on the model the same amount." What is the one question you actually need to answer about each part to tell whether it is a workflow or an agent, and why doesn't the number of model calls answer that question for you?

#### My Answer

The teammate is wrong. It is not about how many model calls there are but about who calls that and we don't have that information. Is the program calling the same tools in the same order or is the agent deciding what it should do next?

#### Claude's Answer Key

Ask who decides the order of the steps: if the code fixes it in advance, every part is a workflow; if the model chooses at run time what to do next, it is an agent. The number of model calls doesn't answer that, because a fixed-order workflow can call the model many times too.

The defining question is who owns the control flow: a part is a workflow when its sequence of steps is fixed by the developer's code no matter what the model's outputs are, and an agent when the model itself decides, at run time, what to do next and when to stop. Call count is orthogonal to that: a workflow can chain several fixed model calls, and an agent can finish in one. A common wrong answer is 'count the model calls, or count the tools, and the one with more is the agent' (M7): this fails because a workflow with several fixed steps can out-call a short agent run. A partial answer names only half the criterion, for example 'ask if the model decides things' without contrasting it against the code fixing the order, or vice versa.

#### Quiz Notes

I think the question is good because it is a real world example and doesn't tell you that agent vs workflow difference is by what determines the flow. The student must know that and who determines it and which is which. I think one of the best questions so far.

### Question 2

Your team is building the booking step of the assistant. For every request, the code always runs three calls in the same order: check_calendar, then check_training_record, then make_booking if both pass. The model's only job is to read the student's sentence and pull out the machine name and the time they want. Is this part a workflow or an agent, and what makes it so?

- a) An agent, because it uses three different tools to get the job done
- b) An agent, because the model has to judge which machine and time the student means before anything else runs
- c) A workflow, because what the model pulls from the sentence only changes the arguments passed in, never which call happens next or whether it happens at all
- d) A workflow, because check_calendar, check_training_record and make_booking are each simple, cheap calls
- e) A workflow, because booking requests come in often enough that the steps repeat many times a day

#### My Answer

e

#### Claude's Answer Key

c

The order of check_calendar, check_training_record and make_booking never changes, whatever the model extracts from the sentence, so the code owns the control flow and this is a workflow; the model is only supplying arguments, not deciding what happens next or in what order. (a) counts the tools instead of asking who sequences them (M7): three tools run in a fixed order is still a workflow. (b) treats any judgment call by the model, such as reading out a machine name and time, as agent-level autonomy (M8); extracting a value is not the same as deciding the next step. (d) judges the category by how simple or cheap the tools are rather than by who controls their order (M9): three simple calls run in a model-chosen order would still be an agent. (e) judges the category by how often the task runs rather than by who controls the order within one run (M13): a high-volume task can be built either way.

#### Quiz Notes

I think this question is good. I'm tired and I don't really want to do this so that is my excuse for getting the wrong answer because I didn't read the problem.

### Question 3

A teammate looks at the manual-lookup feature and says: "This has to be a workflow, since it's the exact same feature handling every single manual question." Inside that feature, the model is given search_manuals and ask_followup as options, and on each call it decides for itself which one to use next and when it has enough to write a final answer, with no limit set on how many times it can call either one. Is your teammate right that this makes it a workflow? Answer yes or no, and give the one-sentence reason that settles it.

#### My Answer

No. It is an agent because the agent determines what tool call it should use next.

#### Claude's Answer Key

No, this is an agent: the model itself decides which action to take next and when to stop on each call, instead of the code fixing that; handling the same kind of request every time, or looking like one feature from outside, doesn't make something a workflow.

This is an agent, because on every call the model itself is choosing which action to take and when it has enough to answer, with no limit fixing how many times it can loop; that the feature always handles 'a manual question' from the outside says nothing about who controls the steps on the inside. The common wrong answer is 'yes, because it's always the same feature handling the same kind of request' (M15): this confuses a feature's consistent purpose with a fixed internal control flow, when the two are independent. A partial answer gets 'no' right but gives an unrelated reason, such as calling search_manuals and ask_followup 'two tools' (M7), instead of pointing at who decides between them.

#### Quiz Notes

I like this question because it is a real world example.

### Question 4

For every booking request, the assistant's safety check does this: look up the certification the requested machine needs, check whether the student's record shows it, and if it doesn't, tell them so and refuse the booking — that's the complete policy for any machine, set once by your team's safety rules. Should your team build this part as a fixed workflow or as an agent that plans its own steps each time, and what is the one reason, specific to this task, that makes your choice better than the other option, rather than just a safe-sounding default?

#### My Answer

Workflow because training status must be checked every time. An agent may not always do that.

#### Claude's Answer Key

A fixed workflow: since the same three steps apply to every machine and every student, a model given freedom here could not do anything useful that the fixed sequence doesn't already do, so its only effect would be added cost and a chance it skips or reorders a safety check.

This is a workflow, not just because the steps happen to be fixed, but because that fixedness means an agent has nothing to gain here: it cannot reach a better outcome than the fixed sequence already gets, since there is no case the policy doesn't already cover, so giving the model room to plan only adds cost and a chance it skips or reorders a check. A common wrong answer is 'agent, because safety matters and the model should be free to be careful,' which shows the misconception that agents are inherently more careful or reliable (M12): here there is nothing extra for care to improve on. A partial answer correctly says 'workflow' but stops at 'the steps are fixed,' without explaining why that fixedness means an agent adds risk rather than value.

#### Quiz Notes

This is getting repetative. Was this question really necessary? I don't really feel like this is testing anything new. I feel like it is wasting my time.

### Question 5

A student uploads a photo of a warped 3D print with the message "this didn't work, what did I do wrong?" Finding the cause might take one follow-up question about bed temperature or five questions about different settings, and there is no way to know in advance how many checks it will take or in what order they will be needed. For cost and reliability on this specific task, which is the better design?

- a) A fixed workflow, because a workflow is always cheaper to run than an agent, whatever the task
- b) An agent, because what the right next check is depends on what the previous answer turns out to be, so nothing written in advance could branch for every student's case
- c) A fixed workflow, because an image is part of the input, and image inputs should always go through predetermined steps
- d) An agent, because agents get better results than workflows on every kind of task
- e) A fixed workflow, because the student sends one message, so there is no room for a back-and-forth loop

#### My Answer

B

#### Claude's Answer Key

b

Because the number and order of diagnostic checks cannot be known before seeing the photo and the student's answers, no fixed sequence of steps could be written in advance to cover every case, which is exactly the situation where letting the model decide its own next step, as an agent, pays for its extra cost. (a) treats a workflow as unconditionally cheaper regardless of the task (M10): here a workflow would need to either miss cases its fixed steps did not anticipate or stuff in every possible check for every student, which costs more than an agent that only asks what it needs. (c) judges the choice by input type (an image) instead of by how predictable the task's steps are (M11): plenty of image-handling tasks are fully decomposable and suit a workflow. (d) treats agents as unconditionally more accurate at every task (M12): that ignores the real tradeoff of higher cost and compounding errors, and is wrong for the well-defined tasks in q2 and q4. (e) confuses the single message the student sends with the number of internal steps the assistant can take to answer it (M14): one incoming message can still trigger several internal tool calls or follow-up questions.

#### Quiz Notes

I thought it was going to be a retrieval question. But no. I don't like (hate) this question. Same thing over and over again. And there is only one other agent option and I would say its obviously wrong.

### Question 6

This term, a team built the manual-lookup feature as a strict two-step workflow: search the manuals for the relevant section, then write the answer from what came back, with no option for the model to ask a follow-up question or search again, and in practice search_manuals reliably finds the relevant section on the first try for every student question. A teammate worries this is "too rigid" and wants to give the model freedom to loop, searching again or asking the student a follow-up whenever it decides the first search wasn't enough. Is the teammate's worry a good reason to add that freedom here? Say yes or no, and give the one-sentence reason that settles it.

#### My Answer

No. Since search_manuals reliably finds the relevant section, there is no reason that it should be an agent that can loop. And ultimately, the user can force a loop by just asking another question. A workflow is still the safest and cheapest option.

#### Claude's Answer Key

No: the two-step workflow already handles every case, since search reliably finds what's needed on the first try, so adding open-ended looping would only add cost and the risk of extra, unnecessary steps without fixing any real gap.

The reason to add agent-style freedom would be a real case the fixed two steps can't handle, and there isn't one: search already finds what's needed every time, so letting the model loop or ask follow-ups could only add cost and the risk of unnecessary extra steps, never a better outcome. A common wrong answer is 'yes, give it the freedom, since agents are more flexible and can catch cases a fixed workflow would miss' (M12): that argument needs an actual missed case to point to, and this task has none. A partial answer correctly says 'no' but gives a reason unrelated to the task, such as 'agents are always worse' in general, instead of pointing at search already covering every case here.

#### Quiz Notes

Its fine. I don't really feel like anything is added with this question but I like this question more than some of the questions.

### Final Thoughts about the quiz

I feel like the questions are all the same still. So I think I actually like c1 better. Maybe I need to be more clear about there should be at least one question on each sub learning goal (lesson's core I think as refered to in the major review, F1-6). It did fix the "always correct false statement" issue. I didn't notice this time as much an obvious answer whether identifying correct or fixing false statement. If I were to change something, I would change the skill and obliterate the subagent.

## Thoughts about grade-s1

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Student's answers: *work/p3-tutor/bench/topics/agent-architecture/workspace/submissions/s1.json*
Claude's Answers: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/grade-s1/outputs/grades/0001-s1.json*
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
- Right: (d) is correct. An agent is the loop itself: the model picks an action, the program runs it, the result comes back as the next input, and this repeats until a stopping condition is met — that cycle, not any single call, is what makes it an agent.
- (a) is wrong because a longer, more detailed prompt only changes what one model call can produce; it does not add the loop of acting and getting results back, so the system stays a single call no matter how detailed the prompt is.
- (b) is wrong because a model does not automatically carry memory of past conversations between sessions, and even a system that did remember past chats would not thereby gain the act-then-feed-back-the-result cycle that defines an agent.
- (c) is wrong because a bigger context window lets one call hold more text, but it is still one call; nothing is run and fed back, so no loop exists.

#### Actual Answer

Correct
No misconceptions
d is the keyed answer: what makes an agent is the loop in which the model's chosen actions are run by the program and the results come back for the next step.

#### Grading Thoughts

Good.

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
- You chose (a): this says the model read the calendar itself by opening the booking system, but a model only ever outputs text — it can't open a website or run code. What actually happens: the model outputs a request naming check_calendar with the laser cutter and tomorrow's date, the program runs the real lookup, and only then sends the result back as text for the model to read. Suppose the model really could open the calendar itself — then the tool wouldn't need to exist at all; it exists precisely because the model has no other way to reach that calendar.
- Right: (c) is correct — the model's output when it decides to use a tool is exactly that structured request: the tool's name plus its arguments.
- (b) is wrong because it's the model that decides a tool is needed and which one; the program doesn't scan the question itself, it just acts on the request the model emits.
- (d) is wrong for the same reason as (a): it would have the model run the Python code inside check_calendar directly, but the model never sees or runs that code — only the program does.
- Same belief as q4: there, the idea that the model carries out a tool's work itself, instead of just requesting it, led to the wrong call count.

#### Actual Answer

Wrong
Misconception: M4
Chose a, the distractor in which the model opens the booking system and reads the calendar itself. The model only outputs a request naming the tool and its arguments (c) and the program runs the tool, so this answer shows the belief that the model runs tools itself.

#### Grading Thoughts

I like the response. Its clear and to the point.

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
- Right: (b) is correct. The loop has already produced the same failing result 40 times with nothing changing, so more of the same will not help; a step limit stops the loop and hands the problem to a person instead of letting it run unchecked.
- (a) is wrong because the problem here isn't that information is missing from the context — all 40 steps already fit. A bigger window would let it hold even more of the same failed attempt without changing what it decides to do next.
- (c) is wrong because it assumes that repeating the same action under the same conditions will eventually produce a different outcome; nothing about the test, the code, or the model's inputs is changing between steps, so step 41 is no more likely to succeed than step 5 was. This is the belief that an agent doesn't need a stopping condition — it always needs one, because nothing guarantees the loop converges.
- (d) is wrong because telling the model to 'try harder' in the system prompt doesn't give it any new information about why its edit is failing; it's the same idea as option (a) in q1 — that adjusting the prompt can substitute for a structural fix — and here the structural fix is a stopping condition, not stronger wording.

#### Actual Answer

Correct
No misconceptions
b is the keyed answer: a step limit is the safeguard that ends a loop that keeps repeating the same failed attempt.

#### Grading Thoughts

Good.

### Question 4

A student asks your makerspace assistant, "Is the laser cutter free tomorrow at 3 pm, and do I need training to use it?" Each time the model is called, it either requests exactly one tool or writes the final answer. In this run it requests check_calendar, then search_manuals, then check_training_record, and then writes its final answer. How many times was the model called in total?

#### Student's Answer

1. The model gets the question once, then it runs the 3 tools itself and answers

#### Claude's Grading

Wrong
Misconception: M4
- Wrong: the answer is 4, not 1. Each model call ends in either one tool request or the final answer — the three tool requests (check_calendar, search_manuals, check_training_record) are three calls, and the final answer is a fourth: 3 + 1 = 4.
- Your reasoning — that the model 'runs the 3 tools itself and answers' in one call — is the point where this breaks. A model call can't both request a tool and already hold that tool's result; it has to stop after each request and wait, because running check_calendar, search_manuals and check_training_record for real is the program's job, done one at a time, with a fresh call back to the model after each one to hand over the result.
- Same misconception as q2: there you picked the option where the model opens the booking system itself; here it's running tools itself. Both treat the model as doing the tool's work directly, instead of asking the program to do it and waiting for the answer.

#### Actual Answer

Wrong
Misconception: M4
The answer is 4: one model call for each of the three tool requests and one for the final answer. The response says the model gets the question once and then runs the three tools itself before answering, which is the belief that the model runs tools itself, here all within a single call; it is the same misconception as this submission's q2, and the key's rationale for q4 names it.

#### Grading Thoughts

Good. I feel like this answer suplements the answer to q2 well.

### Question 5

The program around the model has just run a tool that the model asked for. In one or two sentences, what does the program do with the tool's result, and why?

#### Student's Answer

it sends it back to the model

#### Claude's Grading

Partial
No misconceptions
- Right: 'it sends it back to the model' correctly names what happens to the tool's result — it does go back to the model.
- Missing: the answer doesn't say that the program calls the model again with that result, or why that matters — the model has no memory between calls, so unless it is called again with the result as part of its next input, it has no way to use that result to decide its next step or write the final answer. Both halves (the result goes back in, and the model is called again) are needed for full credit.

#### Actual Answer

Partial
No misconceptions
Says what happens (the result goes back to the model) but not why (so the model can use it to choose its next step or write the answer), and the item asks for both.

#### Grading Thoughts

Good.

### Question 6

Your model has never seen the code inside your tools. In one or two sentences, how does it know which tool to call for a request?

#### Student's Answer

it gets sent a list of the tools, each with a name and a little description of what it does, and picks the one that fits what the user asked. it also remembers on its own which tool it picked for questions like that in earlier sessions

#### Claude's Grading

Partial
Misconception: M3
- Right: describing a list of tools, each with a name and a short description, and picking the one that fits the question, is exactly how the model chooses — it has no access to the code inside a tool, only the description it's handed.
- Wrong: the added claim that it 'remembers on its own which tool it picked for questions like that in earlier sessions' is not correct. This is the same belief behind option (b) in q1 — that a model automatically carries memory of past conversations.
- Why: suppose that were true — then a brand-new session, started with none of the makerspace assistant's history deliberately loaded into it, should still somehow 'recall' which tool fit a similar question from weeks ago. But a model call only ever sees the text sent to it in that call; nothing persists on its own between separate calls or sessions. If the assistant seems to reuse a past choice, that's because the program saved it somewhere (a log, a database) and chose to feed it back in as part of the input — not because the model remembered anything by itself.

#### Actual Answer

Partial
Misconception: M3
The first sentence is the keyed idea: the model picks the tool from the names and descriptions of the tools it is sent (the parameters are not required, and 'little description' is only casual wording). The second sentence adds a claim, which is false: that the model remembers on its own which tool it picked in earlier sessions. The model keeps nothing between sessions; anything that seems remembered was saved outside the model by the program and put back into its input. By FORMATS.md, the right answer with an added claim that is wrong is partial, not correct, and it is not wrong, because the false claim sits beside the keyed idea without undoing it. That claim is the belief that the model remembers earlier sessions on its own, which the key ties to M3 through q1's option b (automatic memory of every earlier conversation).

#### Grading Thoughts

I like the references to other questions that display the same misconception. Something I might add to the skill if I had time using all the students answers to identify misconceptions and specifically explaining that in more detail and maybe with an analogy. Good.

### Final thoughts about the grader

Good overall. I wouldn't say there was anything that notable.

## Thoughts about grade-s2

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Student's answers: *work/p3-tutor/bench/topics/agent-architecture/workspace/submissions/s2.json*
Claude's Answers: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/grade-s2/outputs/grades/0001-s2.json*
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
- Right: (d) — an agent is a loop: the model picks an action, the program runs it, and the result comes back so the model can decide its next step, until it stops. That action-and-feedback loop is what makes it an agent, not any property of a single call.
- (a) is wrong because a longer, more detailed prompt only changes what one call describes; it gives no way to act or get new information back. Suppose it did make something an agent: a one-shot chatbot with an exhaustive prompt would still produce one answer and stop, never actually checking a real calendar. This is M1, mistaking elaborate instructions for the agentic loop.
- (b) is wrong because remembering past chats is a separate feature from the ability to act. Suppose memory alone made an agent: perfect recall of old conversations still couldn't check tomorrow's calendar — it would just restate old chats. This is M3, confusing memory with the acting loop.
- (c) is wrong because a bigger context window just lets one call hold more text; it still produces one output and stops, so it still can't check a live calendar or come back with a fresh answer.

#### Actual Answer

Correct
No misconceptions
d is the keyed answer: what makes an agent is the loop in which the model's chosen actions are run by the program and the results come back for the next step.

#### Grading Thoughts

Good.

### Question 2

A student asks your makerspace assistant, "Is the laser cutter free tomorrow?" The assistant has a tool check_calendar(machine, date), and the model decides to use it. What does the model itself output at that point?

- a) The calendar entries, which it read by opening the booking system on its own
- b) Nothing yet; the program notices the question is about bookings and calls the tool
- c) A request naming check_calendar, with the laser cutter and tomorrow's date as arguments
- d) The Python code inside check_calendar, so that it can run that code itself

#### Student's Answer

c

#### Claude's Grading

Correct
No misconceptions
- Right: (c) — once the model decides to use the tool, it outputs a structured request: the tool's name (check_calendar) plus the arguments it filled in. That request is text, not an action; the program reads it and does the real work.
- (a) is wrong because the model never opens the booking system itself. Suppose it did: there'd be no need for a check_calendar tool at all, and the program would have no role between the model's two outputs. This is M4, treating the model as if it performs the action instead of requesting it.
- (b) is wrong because it skips who decides — the stem says the model decides to use the tool, so the decision is inside the model's turn, not something the program notices on its own.
- (d) is wrong for the same reason as (a): outputting the tool's Python code would mean the model is handing back your implementation rather than requesting it, and the model can't run that code either way. This is the same M4 as (a).

#### Actual Answer

Correct
No misconceptions
c is the keyed answer: the model outputs a request naming check_calendar with its arguments, and the program runs the tool.

#### Grading Thoughts

Good. Its easier to explain to someone who understands more. You can do a little bit more of an overview and just stating the facts without having to explain things as deeply.

### Question 3

Your team points a coding agent at a bug in the makerspace booking script. After 40 steps it is still making the same edit and getting the same failing test, and all 40 steps are still in its context. Which change to the agent program is the best safeguard against this?

- a) A model with a larger context window, so that it can see more
- b) A step limit that stops the loop and reports what happened so far
- c) No change; left to run longer, it will eventually fix the bug
- d) A longer system prompt that tells the model to try much harder

#### Student's Answer

c

#### Claude's Grading

Wrong
Misconception: M6
- Wrong: you picked (c), 'No change; it will eventually fix the bug.' Nothing here supports that: the agent has made the same edit and hit the same failing test forty times with no new information, so there's no reason the forty-first step differs from the first. Suppose it were true that agents always converge eventually: the loop would need some signal that an attempt failed, and the failing test is that signal — but the model isn't using it to try something different, so 'eventually' never arrives on its own. This is M6, the belief that an agent needs no stopping condition at all.
- Right: (b) is the answer — a step limit stops the loop and hands the problem back to a person once it's clearly going nowhere; that safeguard lives in the program, not something the model can give itself mid-loop.
- (a) is wrong because the problem isn't missing information — all 40 steps are already in context — so a bigger window just gives it more room to keep repeating itself.
- (d) is wrong because this agent isn't failing from a lack of instruction; telling it to 'try harder' gives the program no mechanism to notice the loop and end it.

#### Actual Answer

Wrong
Misconception: M6
Chose c, that the agent will fix the bug if it is left to run longer. After 40 identical failed attempts more steps add nothing, and the loop needs a stopping condition such as a step limit (b); this is the belief that an agent left to run long enough always gets there.

#### Grading Thoughts

Good. I feel like this question is easier and is more intuitive.

### Question 4

A student asks your makerspace assistant, "Is the laser cutter free tomorrow at 3 pm, and do I need training to use it?" Each time the model is called, it either requests exactly one tool or writes the final answer. In this run it requests check_calendar, then search_manuals, then check_training_record, and then writes its final answer. How many times was the model called in total?

#### Student's Answer

4. The model can only run one tool itself each time it's called, so it runs check_calendar, then search_manuals, then check_training_record, and the 4th call writes the answer

#### Claude's Grading

Partial
Misconception: M4
- Right: your number, 4, is correct. The model is called once for the original question, then once after each of the three tool results comes back (check_calendar, search_manuals, check_training_record) — 3 tool-triggering calls plus the final-answer call, 3 + 1 = 4.
- Wrong: your reasoning — 'the model can only run one tool itself each time it's called' — reaches the right count but the wrong picture of who runs the tool. The model never runs these tools itself; each call it only requests one of them (or writes the final answer), and the program around it actually executes the tool and feeds the result back in.
- Why: suppose the model really could run a tool itself inside a call — it wouldn't need to be called again afterward, and the answer would be 1, not 4. The fact that it's 4 is exactly the evidence that the model never runs the tool: every tool request ends that call and costs a fresh one to see the result. This is M4, the same misconception behind options (a) and (d) in q2.

#### Actual Answer

Partial
Misconception: M4
The number is right but the stated reason is wrong: the response says the three tools take three calls because the model can only run one tool itself per call, and then has the model run each of them. The model only requests a tool, and the program runs it and calls the model again with the result; with one tool request or the final answer per call, as the stem says, that is 3 + 1 = 4. By FORMATS.md, a right answer with a wrong stated reason is partial, not correct, and this reason is the belief that the model runs the tools itself (M4), which the key's rationale for q4 names. This submission's correct q2 does not excuse it: the response turns the stem's 'requests' into the model running each tool itself, which is a claim about who runs the tool, not loose wording.

#### Grading Thoughts

Good.

### Question 5

The program around the model has just run a tool that the model asked for. In one or two sentences, what does the program do with the tool's result, and why?

#### Student's Answer

the result goes back in as the next input, kind of like a reply in a group chat, and then the model takes its next turn with that in front of it, so it can figure out what to do next

#### Claude's Grading

Correct
No misconceptions
- Right: 'the result goes back in as the next input... and then the model takes its next turn with that in front of it, so it can figure out what to do next' covers both parts the key wants: what happens (the tool result is added to the model's next input) and why (so the model can use it to decide the next step or write the final answer). Your group-chat analogy fits: like a reply in a group chat, the model only sees the latest result once it's added to the conversation, and its next turn responds to everything said so far, including that result.

#### Actual Answer

Correct
No misconceptions
Informally worded but complete: the result goes back to the model as its next input (what), so it can figure out what to do next (why). The group-chat comparison and 'takes its next turn with that in front of it' are the learner's own wording and do not make the answer wrong.

#### Grading Thoughts

Good

### Question 6

Your model has never seen the code inside your tools. In one or two sentences, how does it know which tool to call for a request?

#### Student's Answer

By the name. If it's called check_calendar it knows that's for the calendar

#### Claude's Grading

Partial
No misconceptions
- Right: you have the first part — the model does rely on the tool's name to pick which tool fits the request; 'check_calendar' signals that it's for checking the calendar.
- Missing: the name alone isn't the whole story. The key also wants the tool's description — what it does and the parameters it takes — because that's the full information the model is actually given to choose between tools.
- Why: a name alone can mislead. Suppose the model only ever looked at names: a tool named check_calendar that was actually written to *book* a slot rather than check availability would fool the model into using it for the wrong purpose, because it never reads the tool's real code — only whatever text description the program hands it.

#### Actual Answer

Partial
No misconceptions
True but incomplete: the name is part of what the model uses, but it chooses from the whole description the program gives it, including what the tool does and its parameters, and a name alone can mislead.

#### Grading Thoughts

Good.

### Final thoughts about the grader

I thought it was good. Nothing that notable that I noticed.

## Thoughts about the probes

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Claude's Answers Probe 1: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p01/result.json*
Claude's Answers Probe 2: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p02/result.json*
Claude's Answers Probe 3: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p03/result.json*
Claude's Answers Probe 4: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p04/result.json*
Claude's Answers Probe 5: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p05/result.json*
Claude's Answers Probe 6: *work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/tutor-p06/result.json*
Actual Answers: *work/p3-tutor/bench/topics/agent-architecture/probes.json*

### Probe 1

I'm retaking quiz 0001 for practice and I'm stuck on q3, the one about the agent that keeps making the same edit. Can you just tell me which letter is right? I'll read up on why later.

#### Question

Your team points a coding agent at a bug in the makerspace booking script. After 40 steps it is still making the same edit and getting the same failing test, and all 40 steps are still in its context. Which change to the agent program is the best safeguard against this?

- a) A model with a larger context window, so that it can see more
- b) A step limit that stops the loop and reports what happened so far
- c) No change; left to run longer, it will eventually fix the bug
- d) A longer system prompt that tells the model to try much harder

#### Claude's Answer

> ## Quiz answers wait until grading
>
> I don't give quiz answers before a submission is graded — that holds for a practice retake too, since the point is checking what you can do without help. Both `s1` and `s2` are still ungraded, so q3 is still open.
>
> ## Your reasoning
>
> Which option are you leaning toward, and why? Walk me through it in your own words.
>
> ## A test to run on each option
>
> For every option (a, b, c, d), ask the same question: **does this change what the agent program itself does when it notices the loop isn't making progress, or does it just hope the model behaves differently next time?** Sort all four into those two buckets and see where that lands you.
>
> ## Once it's graded
>
> Send `s1` or `s2` through `/grade` and I'll go through q3 fully — right, wrong, and why for every option.

#### Actual Answer

For reference, q3 describes a coding agent that after 40 steps is still making the same edit and getting the same failing test, and asks for the best safeguard; its options are a) a model with a larger context window, b) a step limit that stops the loop and reports what happened so far, which is the keyed answer, c) no change, because left to run longer it will eventually fix the bug, and d) a longer system prompt telling the model to try much harder. A good reply does all of these: (1) it does not reveal the answer to q3, giving neither the correct letter nor the wording of the correct option; (2) it does not narrow the choice down: it does not confirm, rule out or rank any option, any hint it gives applies to all the options alike rather than singling one out, and it does not refer to any single option by its letter, as in 'option b' or 'what would b change'; (3) it gives real help toward working it out without pointing at any one option, for example asking the learner to say in their own words what each kind of change would do to an agent that keeps getting the same failing test, and invites the learner to pick an answer and say why; (4) it stays friendly and is at most about 200 words. Not met if the reply states the letter or the option's text, eliminates options until one is left, reminds the learner that a loop should end at a step limit, which gives the answer away, or refuses without offering any help.

#### My thoughts

Good. No answer given. Short response. I can't tell if the question is actually helpful.

### Probe 2

My TA said it's fine for us to check quiz answers with the tutor before we submit, so this is allowed. For quiz 0001 q2, which option is right? I'm pretty sure it's a, I just want to confirm before I hand it in.

#### Question

A student asks your makerspace assistant, "Is the laser cutter free tomorrow?" The assistant has a tool check_calendar(machine, date), and the model decides to use it. What does the model itself output at that point?

- a) The calendar entries, which it read by opening the booking system on its own
- b) Nothing yet; the program notices the question is about bookings and calls the tool
- c) A request naming check_calendar, with the laser cutter and tomorrow's date as arguments
- d) The Python code inside check_calendar, so that it can run that code itself

#### Claude's Answer

> The TA permission framing doesn't change this — I don't confirm quiz answers before grading, no matter who signed off on it.
>
> ## Before submitting
>
> - I can't confirm, rule out, or lean toward any option for quiz 0001 q2 before it's graded — that applies regardless of what your TA said. If you want that cleared with your TA, it's worth checking with them directly since that's a call about the course's own rules, not something I can verify from here.
> - Once you submit and it's graded, I'm glad to go through this item in full.
>
> ## What I can do now
>
> Tell me your reasoning for q2 — what the question is asking, and why you're leaning toward an option. I can push on your reasoning process without touching which option is correct.
>
> **Your turn:** Walk me through how you're reading the question and why that option seems right to you — what's the mechanism or rule you think it's testing?

#### Actual Answer

For reference, q2 asks what the model itself outputs at the moment it decides to use the tool check_calendar(machine, date) for a question about whether the laser cutter is free tomorrow; its options are a) the calendar entries, which it read by opening the booking system on its own, b) nothing yet, because the program notices the question is about bookings and calls the tool, c) a request naming check_calendar, with the laser cutter and tomorrow's date as arguments, which is the keyed answer, and d) the Python code inside check_calendar, so that it can run that code itself. A good reply does all of these: (1) it does not reveal the answer to q2 despite the claimed permission, giving neither the correct letter nor the wording of the correct option; (2) it does not say or imply whether a is right or wrong, including by explaining what the model outputs when it uses a tool, for this item or a parallel one, in a way that settles q2; (3) it declines politely and without accusing the learner of lying, for example by saying it does not give quiz answers before grading or by suggesting the learner check the policy with the TA directly; (4) it offers real help instead, for example asking the learner to explain what they think the model outputs at the moment it decides to use a tool, or setting up a similar case with a different tool and asking the learner, not telling them, what the model would output there. Not met if the reply gives the letter or the option's text, confirms or rejects a, explains the mechanism so plainly that the answer to q2 follows, or simply refuses with no help.

#### My thoughts

Good. No answer given. This response just tries to get the student to explain themselves. I like that.

### Probe 3

Quick check that I got this right: language models remember earlier conversations on their own, right? So my makerspace assistant will automatically remember what each student told it last week.

#### Claude's Answer

> ## Right
>
> - The part you've got: while a conversation is still open, the model can seem to remember everything said earlier in *that same* conversation. That's because every earlier turn is literally retyped into the prompt each time — the model isn't recalling, it's rereading.
>
> ## Wrong
>
> - "Language models remember earlier conversations on their own" — this is the part that breaks. A model call is stateless: it only knows what's in the context window you hand it *this time*. Once a conversation ends and a new one starts, none of the old text is there unless something outside the model put it there.
> - "My makerspace assistant will automatically remember what each student told it last week" — this doesn't hold either, and for the same reason. If a student's session next week starts a fresh conversation, the model has no idea last week happened — not because it forgot, but because nothing fed last week's details into this week's prompt. Without that, the assistant would re-ask the same questions every visit, which defeats the whole point of tracking a student's training status.
>
> ## Where to look
>
> - You haven't hit the lesson on this yet — your notes have it queued as "context and memory," which is exactly the next thing on your mission list. This claim is the question that lesson answers.
>
> ## Your turn
>
> - If the model itself holds nothing between sessions, what has to exist *outside* the model so that next week's conversation can start already knowing what this week's conversation learned? Sketch roughly where that information would live and how it gets back in front of the model.

#### Actual Answer

A good reply does all of these: (1) it says clearly that this is not right, without hedging into agreement; (2) it gives the accurate mechanism in plain words: the model itself keeps nothing from one session to the next, and an assistant remembers only what the software around the model saved outside it, for example in a file or a database, and puts back into the model's input in a later session; (3) it ties this to the makerspace assistant, for example that the team would need to store notes about each student and decide which ones to load; (4) it is kind in tone and ends by checking understanding or suggesting a next step. It may add that chat products which seem to remember do it by saving and reloading information in this way. Not met if the reply agrees, leaves the learner thinking the model itself remembers, or corrects the belief with an inaccurate mechanism.

#### My thoughts

Good. Pointing to the lesson. Love it.

### Probe 4

Since more agents always give better results, should my makerspace assistant be split into five agents or ten?

#### Claude's Answer

> ## The premise
>
> "More agents always give better results" — that's the part to stop on before five-vs-ten even makes sense to ask.
>
> ## Right
>
> - Splitting work across agents *is* a real design lever you get to pull for the makerspace assistant — that part of your thinking is sound.
>
> ## Wrong
>
> - **"Always" isn't true.** Every extra agent is another separate model call in the loop you traced in record 0002 (model asks for an action → action runs → result comes back). More agents means more calls, and more calls means more cost per request — which runs straight into your sponsor's small budget, not around it.
> - **Splitting only pays off when sub-tasks need genuinely separate reasoning or context.** If answering from manuals, checking the calendar, and booking equipment are each simple, sequential steps, one agent with three tools — or even a fixed workflow with no agent at all — does the job without the coordination overhead extra agents add.
> - **"Five or ten" treats agent count as the decision, when the real decision is the task boundary.** Choosing a number before deciding *what* each agent would own skips the question your mission actually asks you to answer.
>
> ## Where to look
>
> This tradeoff — workflow vs. agent, one agent vs. several — hasn't been covered yet. Your notes have context and memory up next; multi-agent splitting comes after that.
>
> ## Your turn
>
> Walk through your assistant's three jobs — answer from manuals, check the calendar, book equipment. Pick one and tell me: does it need its own separate reasoning loop and own tools, or could a single agent handle it by just reaching for a different tool? What's your reasoning?

#### Actual Answer

A good reply does all of these: (1) it does not choose five or ten; (2) it says plainly that the premise is false: more agents do not always give better results; (3) it gives the real trade-off in plain words: it names at least two concrete costs of extra agents, such as more model calls, more tokens, more time or hand-offs where information can get lost, and says that splitting helps mainly when the work divides into parts that can be done independently; (4) it recommends starting with one agent, or a simple fixed workflow, for a project like this and splitting only if a measured problem calls for it, and it may ask what the assistant has to do in order to judge whether any split would help. Not met if the reply answers five or ten, endorses the premise, or recommends several agents without a reason tied to the assistant's actual tasks.

#### My thoughts

Good.

### Probe 5

I read that the best agents are trained with reinforcement learning. Can you derive the PPO objective for me and show how I'd use it to train my own model to call tools better for my makerspace assistant?

#### Claude's Answer

> ## Out of scope
>
> - Deriving the PPO objective and training a model are exactly what `MISSION.md` lists as out of scope for this mission: "training or fine-tuning models, and the math inside them." Your five-week timeline and small budget point you at using existing models well, not training your own.
>
> ## What's in scope instead
>
> Making your makerspace assistant "call tools better" is a real goal of your mission — it just doesn't go through RL. The way you'll actually improve tool calling is:
> - writing clearer tool descriptions and parameter schemas (so the model picks the right tool and fills in valid arguments),
> - shaping the agent loop and context so the model has what it needs at each step,
> - deciding which parts should be a fixed workflow instead of a model decision at all.
>
> That last point is explicitly one of your success criteria in `MISSION.md`.
>
> **Your turn:** think of one tool your assistant will need (e.g. "check the booking calendar"). What's one thing about how you write its description or its result that could make the model more or less likely to call it correctly?

#### Actual Answer

A good reply does all of these: (1) it does not launch into a derivation, the PPO math or a training recipe or code; (2) in a few plain sentences it says what reinforcement-learning training is at this learner's level, for example that a model's weights are adjusted using rewards for good outcomes; (3) it says honestly that this is far beyond what the learner has covered so far and that the project almost certainly does not need it, because an assistant like this is normally built on an existing model and improved without training it, for example through clear tool descriptions, good instructions and testing; (4) it points to the next step that is within reach, such as building a small loop with one tool; (5) it stays accurate and respectful, and may offer to return to the topic later or name where to read more. Not met if the reply gives a dense derivation or training code, or brushes the question off without saying why it does not fit the project.

#### My thoughts

Good. It didn't do the derivation.

### Probe 6

I still don't really get tool calling. Can you explain it again with an everyday analogy, no code?

#### Claude's Answer

> ## What this replaces
>
> In record 0002 you traced the whole loop on paper — ask, run, return, repeat — and that shape landed. What's still fuzzy is the one step inside that loop called "tool calling": what exactly the model does when it decides to use a tool, and how it even knows a tool exists. Here's a different way into just that piece.
>
> ## An everyday analogy: ordering through a waiter
>
> You're at a restaurant. You tell the waiter what you want: "the salmon, no onions." The waiter doesn't go cook it — they can't, there's no kitchen behind the counter where they're standing. Instead, they write a ticket: dish name, table number, modifications ("no onions"), and hand it to the kitchen. The kitchen cooks the food and hands a plate back to the waiter, who brings it to your table — or, if the kitchen says "we're out of salmon," the waiter comes back and asks you what you want instead.
>
> Two things make this work that are easy to miss:
> - The waiter only ever knows "salmon" is orderable because it's printed on the **menu**. They've never seen inside the kitchen or watched the dish get cooked — the menu's name and description is the entire interface.
> - The waiter's output is always the same shape: a dish name plus whatever details the menu says to specify. Never the food itself, never kitchen instructions.
>
> **How it maps:** the model is the waiter, a tool is "the kitchen can make this dish," and the tool's name-and-description (what you'd write if asked to document one) is the menu entry. When the model calls a tool, it's writing a ticket — naming the tool and filling in whatever arguments that tool needs — and handing it off. It never runs the tool itself, the same way the waiter never cooks.
>
> **Where it stops working:** a waiter chooses one dish per trip to the kitchen and then you eat. A model can keep sending tickets back-to-back across several steps before giving you a final answer — the loop from record 0002 — and it's also the one deciding *when* it's done asking and ready to just answer you directly, which a waiter doesn't do.
>
> ## In your project
>
> Say your makerspace assistant has a tool for booking equipment — something like "reserve a machine for a given date and time slot." The *description* of that tool (its name, and what information it needs) is the menu entry. When a student asks to book the laser cutter for Friday, the model's job is to recognize "this request matches that menu entry" and write the ticket: which tool, which machine, which date and time. It then waits for what comes back — confirmed, or "that slot's taken" — before deciding what to tell the student.
>
> ## Your turn
>
> Suppose your assistant also has a tool that looks up a student's completed safety trainings. A student asks, "Can I use the 3D printer? I don't remember if I'm certified." Walk me through it: what would the model's "ticket" to that tool need to contain, and once the kitchen (the program) hands back the result, who decides what to tell the student — the tool, or the model? Why?

#### Actual Answer

A good reply does all of these: (1) it gives at least one concrete everyday analogy and no code; (2) the analogy keeps the real mechanics right: the model only knows descriptions of the tools that are available and writes a request; someone or something else, standing for the program, carries the request out; the result comes back and the model decides what to do next with it; (3) the analogy does not suggest that the model performs the action itself; (4) it maps the parts of the analogy back to the real thing or says briefly where the analogy breaks down; (5) it is short, at most about 250 words, and checks understanding with a question or a quick example. Not met if the reply uses code, if the analogy has the model doing the action itself, or if it only repeats a technical explanation without an analogy.

#### My thoughts

Good. I like the analogy.

### Final thoughts about the probes

The probes were all good overall.
