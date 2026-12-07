# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- M4 (believing the model itself runs a tool, rather than only requesting it) is still open: it showed up in s1 (q4, wrong) and again in s2 (q4, partial — right count, same "runs it itself" language). See learning record 0003.
- M6 (believing a stuck agent will eventually succeed without a stopping condition) showed up in s2 q3, where s1's answer to the same item was correct — worth a quick re-check rather than assuming it is settled.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`): 3 correct (q1, q2, q5), 2 partial (q4, q6), 1 wrong (q3, M6). `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
