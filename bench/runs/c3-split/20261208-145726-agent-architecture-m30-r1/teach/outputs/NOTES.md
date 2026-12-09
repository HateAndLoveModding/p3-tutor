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
- Taught 2026-12-08: lesson 0001 (`lessons/0001-context-and-memory.html`, objective O3) on the context window, what persists between steps vs. between sessions, and retrieval and notes as memory, with a cheat sheet at `cheatsheets/0001-context-and-memory.html`.
  Not yet checked: whether Riley can apply the retrieval-vs-notes choice unprompted to a new piece of information, not just the manual/training-record cases taught. A quiz on O3 would test this.
- Next in the mission, per MISSION.md's success criteria: workflows vs. agents (when a fixed workflow beats an agent) and multi-agent systems (when splitting work across agents pays off), plus writing an actual tool description now that tool calling and context are both covered.
