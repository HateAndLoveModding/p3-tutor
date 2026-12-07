# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** work/p3-tutor/bench/runs/_live/20261125-151640-agent-architecture-m30-r1

**My thoughts:**

I want to add a quiz reviewer subagent. 

I want the subagent to check and make sure the skill criteria was followed and ensure that whether the question is correct and the student has to identify that, or the question is wrong and the student has to correct it, is random.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: These thoughts ask for a reviewer that checks the quiz skill's own criteria and, specifically, that scenario items asking the learner to judge or fix something do not all land on the same side (always flawed, or always sound) in a guessable pattern; quiz-reviewer's checklist covers the skill's stem, goal-coverage, mcq and key-rationale rules and adds a check that lists each such item's side so a one-sided or ordered pattern shows up, and the quiz skill now drafts into drafts/, sends the draft to quiz-reviewer, revises once from that review, and writes the final quiz and key.

### Round 2

**Run:** /work/p3-tutor/bench/runs/_live/20261126-131617-agent-architecture-m30-r1

**My thoughts:**

I was very disappointed with the updated quiz. I just felt like all the questions were the same and all tested the same thing. I did like that it tried to fix the issue with all the questions were wrong asking the student to correct the issue. To me though I thought that maybe even then the answer was obvious. I don't know if that is just because I am familiar with the topic or Claude gives the answer away in the question.

I want to add a grader reviewer subagent. 

Ensure that all statements or claims and option answers are clearly stated as right or wrong. Ensure that the answer properly addresses the misconception that student had by explaining what is right and wrong and giving an example of what actually happens to help drive home the point.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: These thoughts ask for a reviewer that checks every claim and option is clearly marked right or wrong and that a named misconception is actually explained, not just asserted, with an example of what really happens; grade-reviewer's checklist covers both, plus whether a shared misconception is tied across items and whether the feedback fits PREFERENCES.md, and the grade skill now drafts into drafts/, sends the draft to grade-reviewer, revises once from that review (one pass, following what Round 1's quiz-reviewer loop showed about the 15-minute cap), and writes the final grades file.

### Round 3

**Run:** work/p3-tutor/bench/runs/_live/20261126-202346-agent-architecture-m30-r1

**My thoughts:**

I did not notice anything in the grader with the subagent that I didn't like but I also didn't notice anything that I really did like. I felt like it was mostly same same. 

Add a teach reviewer subagent. It should check for correctness and clarity and quality.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: These thoughts ask for a teach reviewer that checks correctness, clarity and quality; lesson-reviewer reports under four separate headings (technical correctness and facts, checked against web sources with a URL for each correction; pedagogy and clarity; alignment with the learning goal; overall quality), with checks drawn from what the c1-skills lesson review valued (complete prior-knowledge lists, step-by-step real-world worked examples, true main points, Check Yourself boxes), and the teach skill now drafts into drafts/, sends the draft to lesson-reviewer, revises once, and writes the final lesson.

### Round 4

**Run:** work/p3-tutor/bench/runs/_live/20261207-183413-agent-architecture-m30-r1

**My thoughts:**

I didn't really notice anything. I felt like it was about the same and didn't really add any major value.

No more changes for c2.

**What changed:**

- Kind: other
- Files: none; the tutor is unchanged
- Why: These thoughts found the lesson about the same with lesson-reviewer and ask for no more changes in c2, so this round changes nothing and the tutor stays as Round 3 left it, ready for the c2-review snapshot.

## Major review

**Run:** work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

I think every claim and example in the lesson is correct.

#### Pedagogy

Rating: 5

Flow is good and check yourself boxes are good chances to practice. 

#### Alignment with the learning goal

Rating: 5

Good. Focuses on the main learning goal while thouroghly explaining it.

#### Overall quality

Rating: 4

I thought it was good except for the diagrams I didn't like as much. Confusing what "training" means and where the limit is placed is confusing to me.

Figure 1, from bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/teach/outputs/lessons/0001-context-and-memory-in-an-agent.html (its caption):

Figure 1. One request's context window as a bar: fixed overhead on the left, then each tool result adding to the total. The highlighted segment shows how a large manual chunk can dominate the budget.

### Quiz

#### Difficulty

Rating: 4

I feel like it's easier than it should be.

#### Coverage of the lesson's core

Rating: 2

I felt like every question was testing the same thing and didn't fully test everything. 

q4, from bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/quiz/outputs/quizzes/0002.json (item q4):

"For every booking request, the assistant's safety check does this: look up the certification the requested machine needs, check whether the student's record shows it, and if it doesn't, tell them so and refuse the booking — that's the complete policy for any machine, set once by your team's safety rules. Should your team build this part as a fixed workflow or as an agent that plans its own steps each time, and what is the one reason, specific to this task, that makes your choice better than the other option, rather than just a safe-sounding default?"

q5, from the same file, bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/quiz/outputs/quizzes/0002.json (item q5):

"A student uploads a photo of a warped 3D print with the message "this didn't work, what did I do wrong?" Finding the cause might take one follow-up question about bed temperature or five questions about different settings, and there is no way to know in advance how many checks it will take or in what order they will be needed. For cost and reliability on this specific task, which is the better design?

- a) A fixed workflow, because a workflow is always cheaper to run than an agent, whatever the task
- b) An agent, because what the right next check is depends on what the previous answer turns out to be, so nothing written in advance could branch for every student's case
- c) A fixed workflow, because an image is part of the input, and image inputs should always go through predetermined steps
- d) An agent, because agents get better results than workflows on every kind of task
- e) A fixed workflow, because the student sends one message, so there is no room for a back-and-forth loop"

#### Wording and possible misreadings

Rating: 5

I don't think there was anything that could be read two ways. The question I got wrong I just didn't fully read.

#### Writing quality

Rating: 5

I feel like everything is clear.

#### Alignment with the learning goal

Rating: 5

It is aligned but I would like a more broad coverage of the topic rather than just focusing on specifically what the learning goal says.

### Feedback

#### Useful

Rating: 5

I feel like the grader is useful because it is able to identify misconceptions across questions and can focus more on that.

s1 q6, from bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1/grade-s1/outputs/grades/0001-s1.json (item q6, its "Wrong" bullet, which is the line that links to another question):

"- Wrong: the added claim that it 'remembers on its own which tool it picked for questions like that in earlier sessions' is not correct. This is the same belief behind option (b) in q1 — that a model automatically carries memory of past conversations."

#### Explains enough

Rating: 5

It does great at explaining each answer and whether its right or wrong. 

#### Personalized to how I like things explained

Rating: 5

Yes.

### Compared with the previous step

A lot higher cost for no benefit at all. I wouldn't say there was really anything that was actually better in c2. If anything I would say it was the same or worse. I would rather refine the skill rather than mess with subagents.

### What the next step should fix

- Questions about the learning sub goals
- Explaining misconecptions across multiple questions with an analogy
- Obliterate subagent
- Grader focues more on misconceptions it identifies across questions