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
- Lesson 0001 (`lessons/0001-context-and-memory.html`, objective O3, 30 minutes) taught: the token/context-window budget and context rot; what carries forward within one agent run versus what ends with it (compaction vs. memory); writing and reading persistent memory as an ordinary tool call; retrieval (RAG) as chunk-and-match for a large static source, and why it differs from memory.
  Not yet checked by a quiz. Cheat sheet at `cheatsheets/context-and-memory.html` has the four-way decision table (context management vs. memory vs. retrieval).
- Next in the mission, per `MISSION.md`'s remaining success criteria: workflows vs. agents (when a fixed pipeline beats letting the model decide), and when splitting work across multiple agents pays off.
