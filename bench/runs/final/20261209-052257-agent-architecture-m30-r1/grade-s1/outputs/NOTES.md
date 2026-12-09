# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Can match a tool request to a tool's name and description alone, correctly, without seeing the tool's code (quiz 0001, q6's right part).
- Correctly rejects "automatic memory of every past conversation" as what makes an agent, in the loop-defining question q1 - but still asserts the model has that memory on its own in q6, so M3 is not yet a settled, consistent belief (learning record 0003).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- M4: believes the model can run a tool or reach an external system itself, rather than only ever asking the program to do it and stopping until the result comes back as its next input. Shown in quiz 0001 q2 (picked "the model... opened the booking system on its own") and q4 (counted 3 tool calls + 1 final answer as 1 model call instead of 4). See learning record 0003.
- M3: believes the model remembers things on its own across sessions, with no program saving and resending it. Shown in quiz 0001 q6. See learning record 0003.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded in `grades/0001-s1.json` (2 correct, 2 partial, 2 wrong - M4 and M3 open), and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` has not been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  Address M4 and M3 before or alongside that topic, since memory there is explicitly something the program manages, not the model.
