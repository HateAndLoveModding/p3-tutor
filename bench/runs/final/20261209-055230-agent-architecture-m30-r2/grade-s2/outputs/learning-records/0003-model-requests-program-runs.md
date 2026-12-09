# The model only requests a tool; the program is what runs it

Riley correctly picked, on quiz 0001 (q2), that when the model decides to use `check_calendar`, what it outputs is a structured request naming the tool and its arguments — not the calendar entries themselves and not the tool's code. This answers the question learning record 0002 left open: Riley does distinguish the model's turn (deciding and asking) from the program's turn (actually running the tool and reading the real system). Riley also described the resulting loop correctly in q5: the tool's result goes back in as the model's next input, "like a reply in a group chat," so the model's next turn responds to what actually came back.

The belief still resurfaces under a different framing, though: on q4 (a numeric count-the-model-calls question), Riley's correct count of 4 came with the stated reasoning "the model can only run one tool itself each time it's called" — the same M4 belief (the model executes the tool) that q2's wrong options are built on, just not fatal to that particular answer. M4 is not yet solid; it holds under a direct "what does the model output" question but leaks back in once the question is about something else (a count) and reasoning is given off the cuff.

**Evidence:** quiz 0001, submission s2, items q2, q4, q5.

**Implications:** Treat M4 as still open rather than resolved. A future check should ask Riley to narrate, step by step, who does what (model vs. program) across a multi-tool request, rather than relying on a count or a single mcq pick.
