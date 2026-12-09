# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- When the model decides to use a tool, what it outputs is a request naming the tool and its arguments, not the tool's result and not the tool's code; the program is what actually runs the tool and feeds the result back as the model's next input (learning record 0003, quiz 0001 s2 q2 and q5).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Misconceptions still open
- M4 (the model itself executes a tool's code, rather than just requesting it): holds up under a direct "what does the model output" question (quiz 0001 s2 q2, correct) but resurfaces under a different framing, such as reasoning behind a numeric count (quiz 0001 s2 q4, "the model can only run one tool itself each time it's called"). See learning record 0003.
- M6 (a stuck loop with no new information will eventually fix itself, rather than needing an explicit stopping condition): shown in quiz 0001 s2 q3. Ties directly to the mission's small model budget — a runaway loop costs real money. See learning record 0004.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`): 3 correct (q1, q2, q5), 2 partial (q4, q6), 1 wrong (q3, M6).
  `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
