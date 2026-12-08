# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory.html`), objective O3, taught the context window (tokens, cost, context rot), what's kept automatically within a session versus what must be deliberately saved and reloaded across sessions, and retrieval versus notes as the two memory techniques. Not yet checked against Riley's own understanding (no quiz taken on O3 yet).
- `submissions/s1.json` q6 (quiz 0001, ungraded) answered that the model "remembers on its own which tool it picked for questions like that in earlier sessions" — the exact cross-session memory misconception that Lesson 0001's Section 2 now directly addresses. Worth checking, once quiz 0001 is graded or a quiz on O3 is given, whether this corrected.
- Next in the mission, per `MISSION.md`'s remaining success criteria: deciding workflow vs. agent, and when splitting work across multiple agents pays off.
