# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** work/p3-tutor/bench/runs/c2-review/20261207-193117-agent-architecture-m30-r1

**My thoughts:**

Add a planner and researcher subagent for the teach skill. It should split the given learning objective into multiple learning objectives. Each of those learning objectives should then be a section in the lesson file. The learning objectives should be split again into very small pieces that the section then goes over. It should also identify what questions should be asked in the pre-quiz. It should also do the research and identification of the common misconceptions. It should save a comprehensive report of the researched findings and a draft lesson plan to a file.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: A lesson-planner subagent now splits the objective into sub-objectives (one per section) and each into small pieces, picks the pre-quiz questions, researches the facts and common misconceptions, and saves the research report and draft lesson plan to drafts/NNNN-<slug>-plan.md, and the teach skill writes the lesson from that plan, as these thoughts ask.

### Round 2

**Run:** work/p3-tutor/bench/runs/_live/20261208-045416-agent-architecture-m30-r1/teach/outputs/lessons/0001-context-and-memory.html

**My thoughts:**

I didn't notice any drastic differences in the content. I thought the content was good. I liked the diagrams much better though. They explain things better if you ask me. Overall, the lesson seemed slightly different but I can't place what that something different is and it doesn't feel any better or worse per se. It just feels different but the same in the end.

Add a graphic designer subagent for the teach skill. It should also brainstorm what the most helpful diagrams would be. They should help the visual learners by showing them the right and wrong of the common misconceptions. Diagrams are not limited to the misconceptions. They should be used a good amount in the general idea as well anywhere where they might be helpful. Animations may also be helpful.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-figure-designer.md, tutor/.claude/skills/teach/SKILL.md
- Why: A lesson-figure-designer subagent now brainstorms the most helpful diagrams from the plan and draws them as inline SVG, with a right-and-wrong figure for every misconception, figures for each general idea, steps and worked example, and animations where motion explains, and the teach skill places them in the lesson, as these thoughts ask.

### Round 3

**Run:** work/p3-tutor/bench/runs/_live/20261208-054059-agent-architecture-m30-r1/teach/outputs/lessons/0001-context-and-memory.html

**My thoughts:**

Again, I thought the content was still good. I thought the diagrams were even better though. It is very clear what is right and what is wrong. It added two circles that are animated and move to show the flow. I don't really think they added anything significant. The diagrams themselves though I felt like were just better overall. They complement the reading and I would say they help me quite a bit.

**What changed:**

- Kind: other
- Files: none (no change to the tutor)
- Why: These thoughts find the lesson content still good and the figure designer's diagrams better and helpful, and the student asked for no change, so the tutor stays as Round 3 ran it and goes to the c3-split snapshot.

## Major review

**Run:** bench/runs/c3-split/20261208-145726-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

I think every claim and example in the lesson is correct.

#### Pedagogy

Rating: 5

Flow is good and check yourself boxes are good chances to practice. I like how diagrams are more scattered throughout.

#### Alignment with the learning goal

Rating: 5

Good. Focuses on the main learning goal while thouroghly explaining it.

#### Overall quality

Rating: 5

I thought it was great and the diagrams were much better. They seemed much more helpful, clear, and there were more of them which I liked. The only thing with the diagrams is the overlapping text. It is not a giant deal because I could still understand what it was saying. I would give it a 4.8 if I didn't have to give it a whole number because I don't think it's that big of a deal but it does reduce the quality a small amount.

### Compared with the previous step

The diagrams were significantly better. I wouldn't say the other planner/researcher subagent added much.

### What the next step should fix

The issue with overlapping things, esspecially text.
