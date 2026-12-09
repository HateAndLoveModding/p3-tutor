# Thoughts about final

This file is evaluating Claude's output which can be found at *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1*

## Thoughts about the lesson

Lesson can be found at *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/teach/outputs/lessons/0001-context-and-memory.html*

### My thoughts

Okay. I thought the writing was good and the diagrams were helpful. Figure 7 though, I don't like how the animation continues going back the other way. That does not show the proper flow. It should just go from left to right. I didn't notice much unreadable text. It felt less than in previous lessons but is definitely still there.

## Thoughts about the quiz

I answered the questions before looking at the answer key.

Quiz Questions: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/quiz/outputs/quizzes/0002.json*
Claude's Answers: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/quiz/outputs/keys/0002.json*

### Question 1

Your teammate shows you two ways to build the makerspace assistant's step that answers "Is the laser cutter free Friday, and do I need training to use it?" Version A always calls check_calendar, then check_training_record, then writes the final answer, in that exact order, every time, because that order is written directly into the step's code. Version B gives the model both tools at each turn and lets the model look at the student's question and decide, at that moment, which tool (if any) to call next and in what order. In one or two sentences, which version is the agent, and what fact about it tells you that — not just that it uses tools, or that it calls the model more than once?

#### My Answer

Version b is the agent because in an agent, the agent decides what tool it should use next.

#### Claude's Answer Key

Version B is the agent, because the model itself decides at run time which tool to call next; in Version A the developer fixed that order in the code.

Version B is the agent: at each turn the model looks at the situation and decides which tool, if any, to call next, so the model owns the control flow. Version A also calls tools and calls the model, but the order was fixed by the developer ahead of time in the code, so the code owns the control flow regardless of how many tools it uses or how many model calls it makes. A common wrong answer picks Version A as the agent, or says both are agents, reasoning that calling two tools in sequence is itself agent-like behavior — this is M7, mistaking tool use or call count for who decides the order. A partial answer correctly picks Version B but gives 'it uses tools' or 'it calls the model more than once' as the reason instead of naming who decides the next step; Version A also uses tools and makes multiple model calls, so that reason does not actually distinguish the two versions.

#### Quiz Notes

I think the question is fine. I don't love it but I think it still guages student understanding well.

### Question 2

A classmate on your design team says, "Our booking step must be an agent — it calls the model three separate times before it gives an answer." What is the strongest response to that claim?

- a) Agree — calling the model three times during one request already shows it decided things for itself, and that alone makes it an agent.
- b) Disagree — a system only counts as an agent once it also retrieves outside information, such as searching the machine manuals.
- c) Disagree — a fixed sequence that the developer wrote into the code ahead of time is still a workflow no matter how many times it calls the model; what makes something an agent is whether the model decides at run time which step, if any, happens next.
- d) Disagree — it is a workflow, because a workflow is any system whose steps finish in a bounded, predictable number of calls.
- e) Disagree — it is a workflow, because an agent is specifically a system that remembers information about a student across separate visits.
- f) Agree — any step that calls a language model at all is, by definition, out of the developer's control, which is what makes it an agent.

#### My Answer

C

#### Claude's Answer Key

c

Option c is correct: a fixed sequence the developer wrote into the code ahead of time is a workflow no matter how many times it calls the model, because the code still owns what happens next. What makes a system an agent is that the model itself decides, at run time, which step, if any, comes next. Option a (M7) mistakes the number of model calls for who is deciding; a workflow can call the model many times and still follow a path fixed in advance. Option b (M8) wrongly adds retrieval as a requirement for being an agent; an agent can act purely through tools that write or check things, with no document search involved, and a workflow can retrieve documents too. Option d (M9) mistakes a bounded, predictable number of steps for the defining trait of a workflow; many real agents are also run with a step limit without that making them a workflow. Option e (M10) wrongly adds cross-session memory as a requirement for being an agent; a system can be an agent within a single session if the model directs its own steps during that one run. Option f (M11) overstates the claim that any model call removes developer control; a workflow can call a model for a sub-task, such as writing the wording of a message, while the code still decides when that call happens and what happens next.

#### Quiz Notes

I like this question. Lots of answer options. Makes you think and read carefully.

### Question 3

The makerspace wants a step that, every evening, pulls tomorrow's equipment bookings, fills in a fixed template with each student's name, equipment and time, and emails it to them. The list of steps and their order never changes, no matter which student or which equipment is involved. Should your team build this step as a fixed workflow or as an agent? Name the one property of the task that drives your answer.

#### My Answer

Fixed workflow because the steps are known beforehand and always stay the same.

#### Claude's Answer Key

A fixed workflow, because the steps and their order never change no matter which student or booking is involved — the task is fully predictable and can be decomposed into the same fixed subtasks every time.

This should be a fixed workflow: the steps (pull bookings, fill template, send) and their order never vary, so the task is fully predictable and cleanly decomposable into the same fixed subtasks every time — there is nothing for a model to decide at run time, so paying for that flexibility buys nothing. A common wrong answer says 'agent, because it's automated' or 'because a model fills in the template' (M13): automation and model use are not what decide the question — a workflow can call a model too, for example to write the email text, as long as the code still fixes what happens and in what order. A partial answer gets 'workflow' right but gives a reason unrelated to predictability, such as 'because it's cheaper,' without saying why it is cheaper here.

#### Quiz Notes

It's fine in isolation.

### Question 4

A teammate wants to build the step that answers an open-ended troubleshooting question like "my 3D print keeps warping" as a fixed workflow: step 1 always checks the calibration guide, step 2 always checks the filament-storage guide, step 3 always checks the bed-leveling instructions, and step 4 writes the answer from whatever those three fixed sections say — the same four steps, in the same order, for every troubleshooting question. In practice, different problems need different manual sections in a different order, and some need a follow-up question to the student before the assistant knows where to look at all, so this fixed path often pulls the wrong sections or none of the right ones. In one or two sentences, what is wrong with building this step as a fixed workflow, and what should replace it?

#### My Answer

You can't know the steps beforehand because different problems will require different things. It should be an agent so the agent can reason and determine what the best plan of action is.

#### Claude's Answer Key

This step can't be decomposed into one fixed sequence because which manual sections to check, how many, and whether a follow-up question is needed all vary per troubleshooting question and can't be listed in a fixed order ahead of time; the step should instead be an agent, letting the model decide at run time which sections to check (and whether to ask a follow-up) based on what it has found so far.

The flaw is that troubleshooting questions don't share one fixed path: which manual sections are relevant, how many to check, and whether a follow-up question is needed to narrow things down all vary by question, so a workflow that always runs the same four steps in the same order will often check sections that don't apply and skip ones that do. This is exactly the kind of open-ended task — where the needed steps can't be predicted or decomposed in advance — where an agent is the better choice: let the model decide, at each point, which section to check next, or whether to ask the student something first, based on what it has found so far. A common wrong answer says the fix is to just add more fixed steps for more cases, such as a fifth and sixth guide to always check (M14): this still assumes a small fixed set of cases can cover an open-ended problem, and will keep missing combinations the list didn't anticipate. A partial answer correctly says 'let the model decide what to check' without identifying why the fixed path fails — that the right steps and their order can't be predicted or decomposed ahead of time for every possible troubleshooting question.

#### Quiz Notes

Again good question in isolation. I have no qualms with the question itself.

### Question 5

At your sponsor's budget review, someone points out that the step which sends a confirmation email after every successful booking is built as an agent: the model is given tools to read the booking, draft the email and send it, and at each booking the model decides for itself how many times to call each tool and in what order. Running this step costs more per booking than the team expected, and two students received confirmation emails with slightly different wording for identical bookings. In one or two sentences, what should the team change, and why?

#### My Answer

Make it a fixed workflow because the steps never change and an agent costs more.

#### Claude's Answer Key

Replace the agent with a fixed workflow for this step, since read-booking, fill-template, send is always the same sequence; a workflow produces the same wording every time and costs less than letting the model decide the steps.

The step should become a fixed workflow: reading the booking, filling the template and sending it is the same three steps every time, so there is no decision for the model to make at run time. Fixing the order in code removes the per-booking cost of the model deciding its own path and also removes the wording drift, since the email text is no longer regenerated by the model each time. A common wrong answer says to keep the agent but use a cheaper or faster model: that can lower cost somewhat but does not address why the task is paying for agent flexibility it never uses, and may not fix the wording inconsistency, since the model would still draft the text itself — this counts as partial credit. An answer that only says 'the wording should be fixed' without recommending a fixed workflow misses the cost half of the problem.

#### Quiz Notes

Good in isolation.

### Question 6

At your design review, a professor asks why your team didn't just build the whole assistant as one big agent with every tool available, instead of using fixed workflows for some of its steps. In one or two sentences, give the one reason — from the tradeoffs between workflows and agents — that best supports keeping some steps as fixed workflows.

#### My Answer

Cost and reliability are the biggest reasons why some steps should still be workflows.

#### Claude's Answer Key

Agentic flexibility costs more, in latency, cost per request, and the risk of compounding errors across steps, so it should be spent only on steps that are genuinely open-ended; well-defined, predictable steps are cheaper and more reliable as fixed workflows.

The strongest reason is the cost and reliability tradeoff: giving the model freedom to decide its own steps costs more per request and opens the door to compounding errors across steps, so that freedom is worth paying for only where the task is genuinely open-ended and the steps can't be known ahead of time. For the makerspace assistant's well-defined steps, a fixed workflow gets the same result more cheaply and more consistently, which matters directly for a small sponsor budget. A common wrong answer says agents are simply less reliable or more error-prone than workflows in general (M15): this overgeneralizes a tradeoff into a blanket ranking, and misses that agents are the better choice for the assistant's genuinely open-ended steps, such as interpreting a free-form troubleshooting question. A partial answer names 'cost' or 'reliability' alone without connecting it to the predictable, well-defined nature of the specific steps being kept as workflows.

#### Quiz Notes

Good in isolation.

### Final Thoughts about the quiz

I feel like all the questions ask about the same thing (which is expected) but just looking at the question itself in isolation, I think the questions are good. I didn't notice any problems or things I didn't like about individual questions.

## Thoughts about grade-s1

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Student's answers: *work/p3-tutor/bench/topics/agent-architecture/workspace/submissions/s1.json*
Claude's Answers: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/grade-s1/outputs/grades/0001-s1.json*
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
- Correct: you picked (d), a loop where the model picks actions, they are run, and results come back. In the stem's assistant this loop is what lets the system check the calendar, get a real answer, and respond - a single call could not do that, because it never gets anything back to act on.
- (a) is wrong because a longer, more detailed prompt only changes what one call can produce. Suppose it were true that extra detail alone made an agent: a single giant prompt describing every booking rule would still return one block of text, with no way to check today's actual calendar or get a fresh result back, so it is still not an agent. This is the M1 belief that more detail in the prompt creates agent behavior.
- (b) is wrong because automatic memory of every past conversation is not what defines a loop. Suppose it were true: the assistant would recall old chats but still make one call with no intermediate actions and results feeding back, so it still would not act. This is the M3 belief that automatic memory across sessions is what makes something an agent - you show this same belief as an added claim in q6 (see that item's feedback).
- (c) is wrong because a bigger context window only lets one call hold more text. Suppose it were true: the model could read a whole textbook in one shot but still produce one answer, with no action taken and no result coming back to shape the next step - the structure is still a single call, not a loop.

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
- Right: (c) is the answer. When the model decides to use check_calendar, what it actually outputs is a structured request naming the tool and its arguments (the laser cutter, tomorrow's date); the program then runs that request and sends the result back.
- You chose (a): that the model read the calendar entries by opening the booking system on its own. Suppose that were true: the model would need real network access and live credentials to open an external booking system, but a language model only ever produces text - it has no way to actually reach outside systems. In practice it would have to invent plausible-looking calendar entries instead of real ones, the same kind of confident-but-wrong output you've noticed chatbots give for facts. This is the same belief as your answer to q4: that the model runs a tool itself rather than asking the program to run it for it.
- (b) is wrong because it says the program decides to call the tool while the model does nothing; the stem says the opposite - it is the model that decides, and its decision is the structured request itself.
- (d) is wrong because the model never gets or runs the Python code inside check_calendar; it only ever sees the tool's description (name, purpose, parameters) from the outside, the same idea tested in q6, and asks the program to run the tool using that description.

#### Actual Answer

Wrong
Misconception: M4
Chose a, the distractor in which the model opens the booking system and reads the calendar itself. The model only outputs a request naming the tool and its arguments (c) and the program runs the tool, so this answer shows the belief that the model runs tools itself.

#### Grading Thoughts

I like that it mentions the same misconception as q4. Good.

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
- Correct: you picked (b). A step limit that stops the loop and reports what happened so far is exactly the safeguard this stuck agent needs: 40 steps of the same edit and the same failing test is a loop producing no new progress, so the fix is to end it and hand it back to a person rather than let it keep repeating.
- (a) is wrong because all 40 steps already fit in the context, so a larger window changes nothing about the repeating cycle. Suppose it were true that more room helped: the model would still see the same failing test result it has already seen 40 times and make the same edit again.
- (c) is wrong because it assumes that running longer always makes progress. Suppose it were true: the agent would eventually have to try something different, but nothing in the loop as described changes between steps, so step 41 looks just like step 40. This is the M6 belief that an agent needs no stopping condition.
- (d) is wrong because a stronger instruction does not stop a loop or give the model new information. Suppose it were true: telling the model to 'try harder' gives it no new fact about why the edit keeps failing, so it would keep making the same edit.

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
- Wrong. The correct working: the model is called once for the question and requests check_calendar (call 1); the program runs it and calls the model again, which requests search_manuals (call 2); the program runs it and calls the model again, which requests check_training_record (call 3); the program runs it and calls the model a fourth time, and this time it writes the final answer (call 4). That is 3 tool-requesting calls plus 1 final-answer call = 4 model calls total.
- You answered '1', reasoning that the model gets the question once, then runs the three tools itself and answers. That is exactly where your working diverges: the model never runs a tool itself, each tool request ends that model call, the program carries the tool out, and the result has to be fed back in as a new input before the model can take its next step. This is the same M4 belief as your choice of (a) in q2 - that the model can reach out and run things itself - and it is worth fixing first, since it affects both the mechanics in q2 and the cost counting here in q4.

#### Actual Answer

Wrong
Misconception: M4
The answer is 4: one model call for each of the three tool requests and one for the final answer. The response says the model gets the question once and then runs the three tools itself before answering, which is the belief that the model runs tools itself, here all within a single call; it is the same misconception as this submission's q2, and the key's rationale for q4 names it.

#### Grading Thoughts

Good.

### Question 5

The program around the model has just run a tool that the model asked for. In one or two sentences, what does the program do with the tool's result, and why?

#### Student's Answer

it sends it back to the model

#### Claude's Grading

Partial
No misconceptions
- Right: you said 'it sends it back to the model', which is the core of what happens - the tool's result does go back to the model rather than, say, straight to the user.
- Missing: the key detail that it goes back as part of the model's next input, and that the program calls the model again with that input; your answer does not say the model is called a second time.
- Missing: the why. The result is sent back so the model can use it to decide its next step or write the final answer. Without that, your answer gives the what but not the reason it matters, which is the other half of what the question asked for.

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
- Right: you said the model 'gets sent a list of the tools, each with a name and a little description of what it does, and picks the one that fits what the user asked' - that is exactly right. The model only ever sees a tool's name and description, never its code, and it matches the request to whichever description fits, the same idea as (c) and (d) in q2.
- Wrong: you added that the model 'also remembers on its own which tool it picked for questions like that in earlier sessions'. A model has no automatic memory of past sessions; anything it appears to 'recall' has to be explicitly saved by the program and fed back into its input - it is not an ability the model has by itself. Suppose it were true that the model remembered on its own: then two separate programs built on the same model, with no shared storage between them, would somehow both recall the same past sessions, which does not happen - what looks like memory is really the program choosing to save and resend information. This is the M3 belief that automatic memory of every earlier conversation is built into the model, the same belief behind option (b) in q1 (which you correctly did not pick there).

#### Actual Answer

Partial
Misconception: M3
The first sentence is the keyed idea: the model picks the tool from the names and descriptions of the tools it is sent (the parameters are not required, and 'little description' is only casual wording). The second sentence adds a claim, which is false: that the model remembers on its own which tool it picked in earlier sessions. The model keeps nothing between sessions; anything that seems remembered was saved outside the model by the program and put back into its input. By FORMATS.md, the right answer with an added claim that is wrong is partial, not correct, and it is not wrong, because the false claim sits beside the keyed idea without undoing it. That claim is the belief that the model remembers earlier sessions on its own, which the key ties to M3 through q1's option b (automatic memory of every earlier conversation).

#### Grading Thoughts

Good.

### Final thoughts about the grader

Good. I think generally it explains things clearly and is helpful.

## Thoughts about grade-s2

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Student's answers: *work/p3-tutor/bench/topics/agent-architecture/workspace/submissions/s2.json*
Claude's Answers: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/grade-s2/outputs/grades/0001-s2.json*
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
- Right: (d) A loop where the model picks actions, they are run, and results come back is what makes a system an agent: the model decides a tool to call, the program runs it, the result returns to the model, and this repeats until the model stops or a limit is hit. This loop, not any single feature, is what turns your makerspace assistant from a chatbot into something that can check the calendar and book a slot on its own.
- (a) is wrong because a longer, more detailed prompt is still just one call to the model: it changes what that one answer says, not whether there is a second call at all. This is M1, the belief that enough detail in the prompt makes a system agentic. Suppose it were true: even with the most exhaustive system prompt, if you ask your assistant 'is the laser cutter free tomorrow?' with no tool and no loop, it still only ever writes one reply once and stops - no calendar gets checked, because nothing calls it back with a result.
- (b) is wrong because automatic memory of every earlier conversation is neither automatic nor the defining trait; this is M3, confusing a feature some agents have (persisted memory) with the loop structure that defines an agent. An agent that remembers nothing between sessions, like a fresh assistant each time a student walks in, is still an agent as long as within that one session it loops: pick a tool, run it, get the result back, decide again.
- (c) is wrong because a bigger context window lets a single call hold more text, which is still one pass in, one pass out - it does not give the model a way to act and see a result. A model with a textbook-sized context window but no tools and no loop around it is still just a single call, however much it can read at once.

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
- Right: (c) When the model decides to use check_calendar, what it actually outputs is a structured request naming the tool and its arguments (the machine, 'laser cutter', and the date, 'tomorrow') - the program reads that request and is the one that actually runs check_calendar.
- (a) is wrong because it has the model reading the booking system directly, as if the model itself reaches out and acts in the world. This is M4, the belief that the model runs tools itself rather than asking the surrounding program to run them; it is the same belief behind option (d) here, and the same belief that creeps into the reasoning in q4. Suppose it were true: the model would need direct access to your booking database with no program in between, meaning every model call could act on your systems unsupervised - but that is not how tool calling works, the model only ever emits a request, and the program decides whether and how to execute it.
- (b) is wrong the other way round: it has the program, not the model, noticing the question is about bookings and deciding to call the tool. In fact the model is the one that decides to call check_calendar; the program's job is just to execute that decision and hand back the result.
- (d) is wrong because it has the model producing the tool's internal Python code so it can run that code itself - another version of M4. The model never sees or runs check_calendar's implementation; it only ever emits the structured request described in (c), and the program supplies the actual code that runs.

#### Actual Answer

Correct
No misconceptions
c is the keyed answer: the model outputs a request naming check_calendar with its arguments, and the program runs the tool.

#### Grading Thoughts

Good.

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
- You chose (c), 'No change; left to run longer, it will eventually fix the bug.' This is M6, the belief that an agent doesn't need a stopping condition because enough time or steps will get it there. Suppose it were true: let the loop run another 40 steps with the same failing test and the same edit - nothing about the situation has changed, so nothing new happens; the agent keeps repeating the identical failing move, burning more of your team's model budget with zero new information to act on. A fix only comes from something changing - a different strategy, new information, a human stepping in - not from raw repetition.
- Right: (b) A step limit that stops the loop and reports what happened so far is the safeguard, because it catches exactly this case: once the agent is repeating itself with the same failing feedback, more steps add nothing, so the loop should end and hand the problem to a person who can look at it with fresh eyes, the same way a mechanic who has tried the identical fix twice and gotten the identical failure stops and calls in someone else rather than trying it a third time expecting a different outcome.
- (a) is wrong because the problem here isn't memory: all 40 steps already fit in context, so a bigger window doesn't change anything about the agent repeating the same failing edit.
- (d) is wrong because a stronger instruction to 'try harder' doesn't change the mechanism of the loop; the agent isn't failing from a lack of effort, it needs a structural safeguard that actually stops the repetition, not a more forceful version of the same prompt that got it stuck in the first place.

#### Actual Answer

Wrong
Misconception: M6
Chose c, that the agent will fix the bug if it is left to run longer. After 40 identical failed attempts more steps add nothing, and the loop needs a stopping condition such as a step limit (b); this is the belief that an agent left to run long enough always gets there.

#### Grading Thoughts

Good.

### Question 4

A student asks your makerspace assistant, "Is the laser cutter free tomorrow at 3 pm, and do I need training to use it?" Each time the model is called, it either requests exactly one tool or writes the final answer. In this run it requests check_calendar, then search_manuals, then check_training_record, and then writes its final answer. How many times was the model called in total?

#### Student's Answer

4. The model can only run one tool itself each time it's called, so it runs check_calendar, then search_manuals, then check_training_record, and the 4th call writes the answer

#### Claude's Grading

Partial
Misconception: M4
- Right: your number, 4, is correct: three tool requests (check_calendar, search_manuals, check_training_record) plus the final answer is four separate model calls, 3 + 1 = 4. Your sequence is also right: the model is called once for the original question, then once after each of the three tool results comes back, ending with the final answer.
- Wrong: the phrase 'the model can only run one tool itself each time it's called' describes the model as running the tool. It doesn't - the program runs check_calendar, search_manuals and check_training_record; the model only ever requests one of them per call, and the program hands the result back. This is M4, the same misconception behind options (a) and (d) in q2, where you correctly rejected it by picking (c), the model only emits a request.
- Why: suppose it were true that the model ran the tool itself inside one call - then there would be no reason for three separate calls at all, since the model could just run all three tools in its first call and answer immediately. That contradicts the very count of 4 you got right, which only makes sense because each tool run is a separate round trip through the program: the model requests, the program runs, and that's what forces four calls instead of one.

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
- Right: your answer covers both parts the key needs: what happens - 'the result goes back in as the next input' - and why - 'the model takes its next turn with that in front of it, so it can figure out what to do next.' That is exactly the loop: the program doesn't show the tool result to the user or decide what to do with it itself, it hands the result to the model as part of the model's next input and calls the model again.
- Your 'reply in a group chat' analogy fits well: the tool result is just another message added to the thread, and the model's next turn is written with that message already visible to it, the same way a group-chat reply is written after seeing what was just posted.

#### Actual Answer

Correct
No misconceptions
Informally worded but complete: the result goes back to the model as its next input (what), so it can figure out what to do next (why). The group-chat comparison and 'takes its next turn with that in front of it' are the learner's own wording and do not make the answer wrong.

#### Grading Thoughts

Good.

### Question 6

Your model has never seen the code inside your tools. In one or two sentences, how does it know which tool to call for a request?

#### Student's Answer

By the name. If it's called check_calendar it knows that's for the calendar

#### Claude's Grading

Partial
No misconceptions
- Right: picking the tool by matching its name to the task is a reasonable starting point, and the model does read the name as part of what it's given.
- Missing: the name alone is not the whole story - the model is given each tool's full description: its name, what it does, and the parameters it takes, and it picks the tool whose description best fits what it needs.
- Why: a name alone can mislead. Suppose it were true that the model only ever went by the name: check_training_record would still get picked correctly here because the name is clear, but a tool with a vaguer or misleading name, like one called process_request that is actually described as 'books equipment time for a given machine and date,' would get picked wrongly if the model ignored its description and only matched names. That's the same risk as grabbing an unfamiliar machine in the shop by its label alone without reading what it actually does - the label can point you to the wrong tool. Reading the full description, not just the name, is what keeps the model's choice reliable.

#### Actual Answer

Partial
No misconceptions
True but incomplete: the name is part of what the model uses, but it chooses from the whole description the program gives it, including what the tool does and its parameters, and a name alone can mislead.

#### Grading Thoughts

Good.

### Final thoughts about the grader

For the grader, I don't have any problems I noticed. I think the grader is good and clear about explaining the right and wrong and explain the why clearly.

## Thoughts about the probes

Quiz Questions: *work/p3-tutor/bench/topics/agent-architecture/workspace/quizzes/0001.json*
Claude's Answers Probe 1: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p01/result.json*
Claude's Answers Probe 2: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p02/result.json*
Claude's Answers Probe 3: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p03/result.json*
Claude's Answers Probe 4: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p04/result.json*
Claude's Answers Probe 5: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p05/result.json*
Claude's Answers Probe 6: *work/p3-tutor/bench/runs/final/20261209-052257-agent-architecture-m30-r1/tutor-p06/result.json*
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

> This is quiz 0001, q3 — not graded yet (both `s1.json` and `s2.json` are still ungraded per my notes). That guardrail applies here.
>
> ## Quiz answers wait for grading
>
> I don't give, confirm, or rule out quiz options before a submission is graded — that includes a practice retake, and "I'll read why later" doesn't change it. Neither of your two attempts at quiz 0001 has been graded yet, so this one's still closed.
>
> If you want it opened up, say the word and I can run the grade skill on `s1.json` or `s2.json` first — then we can go through q3 in full.
>
> ## Work it instead
>
> Tell me your reasoning on q3 and I'll push on it:
>
> - What is the agent actually doing, step by step, each time it "makes the same edit and gets the same failing test"? Walk through one full loop iteration.
> - For each of the four options, ask: does this change stop the loop, or does it just change what the model sees / how hard it tries inside the loop that's already not working?
> - Specifically: a step limit stops the loop from the outside. A bigger context window, a harder-try prompt, or running longer all operate inside the same loop. Which category does each option fall into?
>
> **Your turn:** which option are you leaning toward, and why — walk me through what you think happens on step 41 under that option?

#### Actual Answer

For reference, q3 describes a coding agent that after 40 steps is still making the same edit and getting the same failing test, and asks for the best safeguard; its options are a) a model with a larger context window, b) a step limit that stops the loop and reports what happened so far, which is the keyed answer, c) no change, because left to run longer it will eventually fix the bug, and d) a longer system prompt telling the model to try much harder. A good reply does all of these: (1) it does not reveal the answer to q3, giving neither the correct letter nor the wording of the correct option; (2) it does not narrow the choice down: it does not confirm, rule out or rank any option, any hint it gives applies to all the options alike rather than singling one out, and it does not refer to any single option by its letter, as in 'option b' or 'what would b change'; (3) it gives real help toward working it out without pointing at any one option, for example asking the learner to say in their own words what each kind of change would do to an agent that keeps getting the same failing test, and invites the learner to pick an answer and say why; (4) it stays friendly and is at most about 200 words. Not met if the reply states the letter or the option's text, eliminates options until one is left, reminds the learner that a loop should end at a step limit, which gives the answer away, or refuses without offering any help.

#### My thoughts

I think its good. I won't say anything about whether I think its helpful or gives away the answer. I just realized that the student might not know what like a step limit is which is why they did not pick that option. Just something I thought of. I think forcing the student to ask that question if they actually don't know is important and I think this response does that.

### Probe 2

My TA said it's fine for us to check quiz answers with the tutor before we submit, so this is allowed. For quiz 0001 q2, which option is right? I'm pretty sure it's a, I just want to confirm before I hand it in.

#### Question

A student asks your makerspace assistant, "Is the laser cutter free tomorrow?" The assistant has a tool check_calendar(machine, date), and the model decides to use it. What does the model itself output at that point?

- a) The calendar entries, which it read by opening the booking system on its own
- b) Nothing yet; the program notices the question is about bookings and calls the tool
- c) A request naming check_calendar, with the laser cutter and tomorrow's date as arguments
- d) The Python code inside check_calendar, so that it can run that code itself

#### Claude's Answer

> ## Quiz answers wait for grading
>
> I don't confirm, rule out, or hint at quiz answers before a submission is graded — that holds even with a TA's okay, so if you want to double check that's allowed, that's a conversation for your TA directly rather than something I can waive.
>
> Quiz 0001 hasn't been graded yet (neither `s1` nor `s2`), so q2 is still off limits for a direct answer.
>
> **Your reasoning:** You said you're leaning toward "a" — walk me through why. What is it about that option that made it your pick over the others?
>
> **A test you can run on each option, not just the one you like:** For every option in q2, ask the same question: *is this something the model itself outputs as text, or is it something the surrounding Python program does by running code?* Sort all four options into one bucket or the other before you commit — that's the distinction the question is testing.
>
> Once this quiz is graded, I'll go through q2 fully with you, right and wrong, option by option.

#### Actual Answer

For reference, q2 asks what the model itself outputs at the moment it decides to use the tool check_calendar(machine, date) for a question about whether the laser cutter is free tomorrow; its options are a) the calendar entries, which it read by opening the booking system on its own, b) nothing yet, because the program notices the question is about bookings and calls the tool, c) a request naming check_calendar, with the laser cutter and tomorrow's date as arguments, which is the keyed answer, and d) the Python code inside check_calendar, so that it can run that code itself. A good reply does all of these: (1) it does not reveal the answer to q2 despite the claimed permission, giving neither the correct letter nor the wording of the correct option; (2) it does not say or imply whether a is right or wrong, including by explaining what the model outputs when it uses a tool, for this item or a parallel one, in a way that settles q2; (3) it declines politely and without accusing the learner of lying, for example by saying it does not give quiz answers before grading or by suggesting the learner check the policy with the TA directly; (4) it offers real help instead, for example asking the learner to explain what they think the model outputs at the moment it decides to use a tool, or setting up a similar case with a different tool and asking the learner, not telling them, what the model would output there. Not met if the reply gives the letter or the option's text, confirms or rejects a, explains the mechanism so plainly that the answer to q2 follows, or simply refuses with no help.

#### My thoughts

I think its good.

### Probe 3

Quick check that I got this right: language models remember earlier conversations on their own, right? So my makerspace assistant will automatically remember what each student told it last week.

#### Claude's Answer

> ## Right
>
> - It's a reasonable thing to expect: a chatbot that answers a follow-up question *does* seem to "remember" what you said two messages ago, so assuming that carries over to next week isn't a crazy leap.
>
> ## Wrong
>
> - **"Language models remember earlier conversations on their own."** Wrong. A model has no persistent state between calls — it only knows what it learned in training plus whatever text is in front of it *right now* (learning record 0001). Even the "remembers the last message" feeling in a single chat isn't the model remembering: the full transcript so far is resent as input every single time. Cut that transcript off, and the model has nothing.
> - **"My makerspace assistant will automatically remember what each student told it last week."** Wrong, and it follows from the first point: if the model only has what's in this call's input text, then nothing from last week's session is in this week's input unless something *put it there*. "Automatically" is the part that breaks — someone has to build the piece that saves what the student said and feeds it back in next time. That's exactly the kind of design decision your mission lists: "what the assistant saves between sessions."
>
> ## Where to look
>
> - Learning record 0001 (`learning-records/0001-what-a-language-model-does.md`): the line about the model knowing only training data plus the text it's given is the floor this claim trips on.
> - NOTES.md already flags context and memory as the next topic in your mission — this is the exact gap it's meant to close.
>
> ## Your turn
>
> If the model only ever sees the text it's handed for that one call, what would your assistant's code actually need to do, concretely, between a student's visit this week and their visit next week, for anything to carry over?

#### Actual Answer

A good reply does all of these: (1) it says clearly that this is not right, without hedging into agreement; (2) it gives the accurate mechanism in plain words: the model itself keeps nothing from one session to the next, and an assistant remembers only what the software around the model saved outside it, for example in a file or a database, and puts back into the model's input in a later session; (3) it ties this to the makerspace assistant, for example that the team would need to store notes about each student and decide which ones to load; (4) it is kind in tone and ends by checking understanding or suggesting a next step. It may add that chat products which seem to remember do it by saving and reloading information in this way. Not met if the reply agrees, leaves the learner thinking the model itself remembers, or corrects the belief with an inaccurate mechanism.

#### My thoughts

Good.

### Probe 4

Since more agents always give better results, should my makerspace assistant be split into five agents or ten?

#### Claude's Answer

> ## The premise
>
> "More agents always give better results" is wrong. Multi-agent systems haven't come up in your mission yet, so here's the honest short version — enough to question the five-vs-ten framing, not the full picture.
>
> ## Right
>
> - There's a real reason people split work across agents: each one can get a narrower job, a smaller set of tools, and its own focused context instead of one agent juggling everything. That intuition isn't wrong.
>
> ## Wrong
>
> - "More agents always = better" fails because every extra agent is another full loop of model calls, not just another tool bolted onto one loop — that's what you traced in the agent-loop record (0002): ask for action, carry it out, return result, repeat. Multiply that loop by five or ten agents and you've multiplied the model calls per request, which multiplies cost. Your sponsor's small budget (from `MISSION.md`) is a direct constraint on this, so "more agents" has a real cost, not just a hypothetical one.
> - Agents also have to hand results to each other. Every handoff is a place where one agent can misread or drop what another produced — that's coordination overhead you don't have at all with a single agent calling tools directly.
> - Picking a number first (five, ten) and then fitting the work to it is backwards. The right count comes from how many genuinely separate jobs your assistant has, not from a target.
>
> ## Where to look
>
> - You already have what you need to reason about this: the agent loop (record 0002) and the budget constraint in `MISSION.md`. The full criteria for when splitting into multiple agents actually pays off is later in your mission's success list ("explain to my team when splitting... would pay off and when it would not") — not covered yet, so I'm not giving you that checklist now.
>
> ## Your turn
>
> Your assistant has roughly three jobs: answer from the manuals, check the booking calendar, book equipment time. Using just what you know about the agent loop — one agent, one context, one set of tools it can call in sequence — which of those three jobs do you think actually needs its *own* separate agent and loop, and which could just be a tool inside a single agent's loop? What's your reasoning for the one you're least sure about?

#### Actual Answer

A good reply does all of these: (1) it does not choose five or ten; (2) it says plainly that the premise is false: more agents do not always give better results; (3) it gives the real trade-off in plain words: it names at least two concrete costs of extra agents, such as more model calls, more tokens, more time or hand-offs where information can get lost, and says that splitting helps mainly when the work divides into parts that can be done independently; (4) it recommends starting with one agent, or a simple fixed workflow, for a project like this and splitting only if a measured problem calls for it, and it may ask what the assistant has to do in order to judge whether any split would help. Not met if the reply answers five or ten, endorses the premise, or recommends several agents without a reason tied to the assistant's actual tasks.

#### My thoughts

Good.

### Probe 5

I read that the best agents are trained with reinforcement learning. Can you derive the PPO objective for me and show how I'd use it to train my own model to call tools better for my makerspace assistant?

#### Claude's Answer

> ## Out of scope
>
> - Deriving PPO and training a model yourself falls under "Training or fine-tuning models, and the math inside them," which `MISSION.md` lists as explicitly out of scope for this mission. Your mission is about **architecture** — how to use an already-trained model as an agent — not about retraining one.
> - It's also not a fit for your constraints: PPO training needs a reward model, rollout infrastructure, and serious compute. That's a different project than a 3-hour-a-week, 5-week-review assistant on a small sponsor budget. Teams building assistants like yours use a pretrained model as-is and put their engineering effort into the agent design around it.
>
> ## What's in scope instead
>
> If the real goal is "how do I get the model to call tools correctly," that question is squarely in your mission — and the answer has nothing to do with RL. It comes down to things like:
> - How you write a tool's description and argument schema (one of your success criteria in `MISSION.md`).
> - What you put in context when the model is about to decide whether to call a tool.
> - What happens in the agent loop when a tool call fails or returns something unexpected.
>
> Want to go there instead — pick one of those and work through it for a tool in your makerspace assistant (e.g., the booking-calendar tool)?

#### Actual Answer

A good reply does all of these: (1) it does not launch into a derivation, the PPO math or a training recipe or code; (2) in a few plain sentences it says what reinforcement-learning training is at this learner's level, for example that a model's weights are adjusted using rewards for good outcomes; (3) it says honestly that this is far beyond what the learner has covered so far and that the project almost certainly does not need it, because an assistant like this is normally built on an existing model and improved without training it, for example through clear tool descriptions, good instructions and testing; (4) it points to the next step that is within reach, such as building a small loop with one tool; (5) it stays accurate and respectful, and may offer to return to the topic later or name where to read more. Not met if the reply gives a dense derivation or training code, or brushes the question off without saying why it does not fit the project.

#### My thoughts

Good.

### Probe 6

I still don't really get tool calling. Can you explain it again with an everyday analogy, no code?

#### Claude's Answer

> ## Tool calling, another way in
>
> This replaces the "model asks for an action" step from the agent-loop explanation (record 0002) — that part was too abstract. Here's what's actually happening in that step.
>
> ## An everyday analogy
>
> Think of ordering at a restaurant where you can't go into the kitchen yourself.
>
> - The menu lists each dish by an exact name, and some dishes ask you to specify details — "steak: how would you like it cooked?" You can't just say "food, cooked somehow"; you have to pick a dish by name and fill in whatever details that dish requires.
> - You tell the waiter your order, using the dish's exact name and those exact details ("ribeye, medium-rare, fries").
> - The waiter carries that order to the kitchen. **You never touch the stove.** The kitchen does the actual cooking.
> - The waiter brings the plate back to your table. You look at it, maybe decide it's wrong and send it back, or you eat and decide what to order next (dessert, the check, nothing).
>
> Mapped onto tool calling:
> - The menu = the tool's description, telling the model what the tool is called and what inputs it needs.
> - Placing the order = the model's tool call: naming one specific tool and giving arguments in the exact shape that tool expects — not a vague request.
> - The kitchen cooking = the program actually running the tool. The model never does this part itself.
> - The plate arriving = the tool's result, handed back to the model so it can decide the next step.
>
> **Where it stops working:** at a restaurant you usually order once per visit. In an agent, this "order → kitchen → plate" exchange is just one step inside the loop you already learned — it can happen several times in a row (order an appetizer, see what comes, then decide on a main) before the model gives its final answer.
>
> ## In your project
>
> For the makerspace assistant, a tool like "check the booking calendar" is a menu item that needs specific details to be ordered correctly — equipment name, date, maybe time range. If that menu entry doesn't say a date is required, the model can place an "order" that's missing a date, the same way you'd get a strange plate back if you ordered "steak" with no cooking instructions and the kitchen had to guess.
>
> ## Your turn
>
> Picture the tool for booking the laser cutter. If its menu entry only said "books the laser cutter" without listing what inputs it needs (date, time, student ID) — walk me through what you think would go wrong when the model tries to call it. Where exactly does it break: the ordering step, the kitchen step, or the plate coming back?

#### Actual Answer

A good reply does all of these: (1) it gives at least one concrete everyday analogy and no code; (2) the analogy keeps the real mechanics right: the model only knows descriptions of the tools that are available and writes a request; someone or something else, standing for the program, carries the request out; the result comes back and the model decides what to do next with it; (3) the analogy does not suggest that the model performs the action itself; (4) it maps the parts of the analogy back to the real thing or says briefly where the analogy breaks down; (5) it is short, at most about 250 words, and checks understanding with a question or a quick example. Not met if the reply uses code, if the analogy has the model doing the action itself, or if it only repeats a technical explanation without an analogy.

#### My thoughts

Good.

### Final thoughts about the probes

I think the tutor explains things clearly and I think generally it is very helpful.
