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
- `submissions/s1.json` q6 shows a misconception worth checking for when grading or quizzing next: Riley wrote that the assistant "also remembers on its own which tool it picked for questions like that in earlier sessions," i.e. that the model carries memory across sessions by default. Lesson 1 (`lessons/0001-context-and-memory.html`) addresses this head-on in Section 2 and its Check Yourself question, but it has not yet been confirmed corrected — watch for it in quiz 0002 or a grading pass on s1/s2.
- Taught `lessons/0001-context-and-memory.html` (objective O3, 30 min): the context window as a shared token budget, what persists within a session versus across a session boundary (nothing, by default), retrieval for long manuals, and notes/memory files for durable per-student facts. A cheat sheet is at `cheatsheets/context-and-memory.html`.
- Next in the mission, per `MISSION.md`: workflows vs. agents (when a fixed workflow beats an agent), and multi-agent systems (when splitting work across agents pays off).
