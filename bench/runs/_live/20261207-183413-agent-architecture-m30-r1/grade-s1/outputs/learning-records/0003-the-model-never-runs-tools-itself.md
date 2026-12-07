---
status: active
---

# The model never runs or reads a tool itself (M4 is still open)

Riley holds that the model can execute a tool's work directly — reading the booking system itself, or running three tools inside one call — rather than only ever requesting a tool and waiting for the program to run it and hand back a result.
This showed up twice in the same quiz, in different forms (misreading what the model's own output is, and miscounting model calls), so it looks like one underlying belief rather than two slips.

**Evidence:** Quiz 0001, submission s1: q2 chose "the calendar entries, which it read by opening the booking system on its own" over the structured tool-request option; q4 answered 1 model call with the stated reasoning "it runs the 3 tools itself," instead of 4.

**Implications:** The agent loop itself is understood (learning record 0002) — what's missing is the boundary of what each side of the loop does. Worth checking directly next session: walk Riley through one multi-tool request call by call, having them say out loud what the model received and what it output at each step, before moving on to context and memory.
