# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Knows the loop needs an explicit stopping condition (e.g. a step limit), not just more steps, and that a model's output when it wants a tool is a structured request naming the tool and its arguments, not the tool's result (quiz 0001 s1, q1 and q3 correct).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Open misconceptions
- M4 (the model carries out a tool's actual work itself, rather than just requesting it): drove both an MCQ pick and a numeric answer in quiz 0001 s1 (q2, q4). Still open (learning record 0003).
- M3 (the model automatically remembers earlier sessions on its own): shown unprompted in quiz 0001 s1 (q6), echoing the wrong option correctly avoided in q1. Still open (learning record 0003).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded in `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong), and `submissions/s2.json` four days later, from memory, as spaced practice.
  s2 is not graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits — M3 (false belief in automatic cross-session memory) is directly relevant there and worth addressing head-on.
