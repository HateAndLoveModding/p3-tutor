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

## Open misconceptions
- M4: thinks the model runs a tool's code itself inside one call, rather than only requesting it and waiting for the program to run it and feed the result back (learning record 0003; quiz 0001 s1, q2 and q4).
- M3: has said, as an aside, that the model remembers tool choices across sessions on its own — rejected the same idea outright elsewhere the same quiz, so likely a slip rather than a settled belief (learning record 0003; quiz 0001 s1, q6, vs. q1 correct).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded as `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong), and `submissions/s2.json` four days later, from memory, as spaced practice — not yet graded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. When teaching it, use M4's fix (tool results only reach the model via the next call's input) as the bridge into what memory has to do deliberately that the model doesn't do on its own.
