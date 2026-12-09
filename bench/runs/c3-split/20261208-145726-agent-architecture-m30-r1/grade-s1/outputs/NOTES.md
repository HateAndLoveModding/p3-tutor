# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Can tell what makes something an agent (the loop) apart from a longer prompt, a bigger model or automatic memory, and can argue why a stopping condition beats letting a stuck loop run longer (quiz 0001, s1: q1, q3 correct).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions still open
- M4 (the model runs tools itself, rather than only requesting them): missed q2 and q4 of quiz 0001 for this reason. Priority to re-teach (learning record 0003).
- M3 (automatic memory of earlier sessions): correctly rejected as an MCQ option in q1, but surfaced unprompted as an added wrong claim in q6's free response. Secondary; check again next session rather than a full re-teach (learning record 0003).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded as `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong), and `submissions/s2.json` four days later, from memory, as spaced practice — s2 is still ungraded and will show whether M4 persisted.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
