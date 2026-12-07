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

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory-in-an-agent.html`, 30 min, objective O3) taught the context window, what's kept between steps vs. between sessions, and retrieval/notes as memory, using the makerspace manual and training-record cases throughout. Not yet quizzed or graded.
- Quiz 0001's key already names M3 as "believing the assistant automatically remembers every earlier conversation it's had with any user." Lesson 0001 teaches directly against this (Section 2's Common Mix-Ups), so a quiz on O3 can reuse M3 for a wrong answer that assumes automatic cross-session memory.
- Next in the mission after context and memory: deciding when a part of the assistant should be a fixed workflow rather than an agent, and when splitting work across several agents pays off.
