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

**Run:** bench/runs/c2-review/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
