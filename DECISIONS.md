# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The teach skill made the most difference. It added the pre-quiz which is helpful for me knowing that I don't have to waste any time reading a section I probably understand and if I took the quiz and realized I actually didn't understand it, I could always go back. I also like that it listed the main points at the end of things you should take away and know. The common misconception boxes are also very helpful. It happened in round 4.

Baseline, bench/runs/c0-baseline/20261103-232709-agent-architecture-m30-r1, lesson 0001-context-and-memory.html:

Warm-up 2 min
Recall
From the agent-loop session: after the program runs a tool, what does it do with the result, and who runs the tool, the model or the program? Answer in your head or on paper first.
Check your answer
The program runs the tool. It then sends the result back to the model as part of the model's next input, and calls the model again. That "next input" is today's topic: what exactly is in it, and what happens  
as it grows?

c1-skills, bench/runs/c1-skills/20261116-194554-agent-architecture-m30-r1, lesson 0001-context-and-memory-in-an-agent.html:

Pre-quiz: what do you already know? 3 min
Answer one question per section. Each answer tells you whether you can skim that section or should read it closely.

Pre-quiz 1 - Covers Section 1: The context window
The makerspace assistant is answering a question. Which of these counts toward the context window of that model call?
- Only the student's latest message and the reply the model writes
- The model's training data plus everything sent in the request
- The system prompt, tool definitions, all messages, tool results and the new output
- The system prompt and every file stored on the assistant's server

Pre-quiz 2 - Covers Section 2: What is kept between steps
The assistant makes a second model call after the calendar tool returns. How does the model know what the student originally asked?
- The model remembers it from the first call
- The API server stores the conversation and looks it up
- The calendar tool passes the question back in its result
- The program sends the earlier messages again in the new call

Pre-quiz 3 - Covers Section 3: Retrieval
A 300-page manual set must be searchable by the assistant on a small budget. What is the best default?
- Paste the whole manual into the system prompt on every call
- Train the model on the manual so it knows it
- Give the model a search tool that returns the few relevant passages
- Replace each manual with a one-paragraph summary

Pre-quiz 4 - Covers Section 4: Notes as memory
A student finishes laser cutter training on Monday and returns on Thursday. Where should "trained on laser cutter" live?
- In the context window, which the model keeps between visits
- In stored data your program saves and reads back at the next visit
- In the model, which learns it from the conversation
- In the first message of Monday's conversation

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I do not think the reviewer for the teach skill added any real value. It caught a duplicate Common Mis-Ups box which is the least of my worries. The quotation that didn't appear word for word in the article is slightly concerning but also doesn't have any negative affect assuming the paraphrased guote is accurate. It end up using a lot of tokens. While mistakes are not ideal, everyone makes mistakes, even teachers. So a couple minor mistakes isn't the end of the world and 6x the token price is not worth it if you ask me. The quiz reviewer I would say provided slightly more value but still not enough to justify the subagent. Supposedly the quiz review caught question stems that gave away their answers. That was not something I noticed or feel like I can speak on because I understand the topic well so my judgement is clouded. The area where I feel like it added value is the judge a claim. It fixed that but I feel like I could probably somehow update the skill to fix that issue. I don't think a subagent is absolutely necessary in order to fix it. And definitely before I commit to a 12x token usage, I would try updating the skill to fix it and then if that doesn't work, then decide if it is work it. But right now, no. For the grade reviewer I feel the same as the teach reviewer. I didn't notice any value that it added. Maybe the things that it found are valid points but again, I think a few mistakes are fine. And if it confuses the student, then the student should use the tutor to clear up the confusion and fix the issue. And again, I don't think 6x token usage is justified in this case. Some of my ratings changed but it was only ever by a point so that is not something I would use too much. I don't know what to attribute to claude's randomness, vs actual change.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The overall quality increased from 4 to 5. That is because of the diagrams. They are so much better and I would say the graphic designer is absolutely worth it. The usage was about 1.3x. I do not think the planner/researcher subagent was worth it. I did not notice any major improvements with having it. I think removing the review subagent from c2 and the planner/researcher subagent but keeping the graphic designer subagent is the play. I would guess it would be 1-1.5 million tokens and I would pay that cost.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

TODO: your answer to prompt 4.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

My prediction is that it will not be great. I am assuming many more multiple choice, almost always 4 answer choices, obviously not correct answers. I am very curious about the content though. My hope and prediction is that this quiz without the skill will have a little bit of a broader range and cover more things and adress my main complaint with the recent runs of the quiz. I have no idea what I would expect the token usage to be. Maybe a little less, like 1 millions tokens.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

TODO: your answer to prompt 6.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

TODO: your answer to prompt 7.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

TODO: your answer to prompt 8.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

TODO: your answer to prompt 9.
