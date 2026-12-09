# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- In forced-choice form, correctly picks that the model only emits a structured tool request (name and arguments), never the tool's result or its code - the program is what actually runs the tool (learning record 0003). Not yet solid when narrating a multi-step run unprompted: free-text reasoning on quiz 0001 q4 still described the model as "running" the tool, even though the model-call count was correct.
- Can state, in their own words, that a tool's result goes back into the model's next input so the model can decide what to do next (quiz 0001 q5, submission s2, correct).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Picks a tool by name alone rather than by its full description (name, purpose, parameters) - quiz 0001 q6, submission s2, partial.

## Open misconceptions
- M6: believes an agent loop doesn't need a stopping condition, that it will "eventually" succeed by running longer - shown on quiz 0001 q3, submission s2 (learning record 0004). Connect to the mission's model-budget constraint when revisiting.
- M4: the model runs the tool itself, rather than the program running it - correctly rejected in forced-choice (q2) but resurfaced in free-text reasoning (q4). Treat as recognised but not yet internalized (learning record 0003).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`: 3 correct, 2 partial, 1 wrong). `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
