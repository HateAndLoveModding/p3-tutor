# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The stopping-condition idea: a stuck loop (same edit, same failing test, no new information) needs a step limit or other explicit stop, not just more steps or a sterner prompt (quiz 0001 q3, correct).
- That a tool's result goes back to the model, and that a model picks a tool from its name and description rather than its code, though both answers so far have been missing the "why" half (quiz 0001 q5, q6, partial).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions still open
- M4: thinks the model carries out a tool's action itself (e.g. "opens the booking system," "runs the tools") rather than only outputting a request for the program to execute. Shown in quiz 0001 q2 and q4; see [learning record 0003](learning-records/0003-model-requests-program-executes.md).
- M3: believes the model automatically remembers things (tool choices, conversations) across sessions, with no program deliberately saving and re-feeding them. Correctly rejected in quiz 0001 q1, but resurfaced in q6 — worth watching for again once memory is taught.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded as `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong), and `submissions/s2.json` four days later, from memory, as spaced practice, not yet graded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits. The M3 slip in q6 means memory is a good moment to re-test that misconception.
