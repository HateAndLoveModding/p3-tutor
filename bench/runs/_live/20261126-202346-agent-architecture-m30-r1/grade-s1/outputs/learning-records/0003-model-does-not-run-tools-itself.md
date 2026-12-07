---
status: active
---

# Open misconception: the model runs tools itself

Riley has a clear, repeated misconception (M4): that the model directly carries out a tool's action (opening a booking system, running a tool's code) inside one call, rather than emitting a request that the program carries out and reports back.

**Evidence:** Quiz 0001, submission s1: q2 (chose "the calendar entries, which it read by opening the booking system on its own" over the correct structured-request answer) and q4 (counted 1 model call, reasoning "it runs the 3 tools itself and answers," instead of 4).

**Implications:** This is the same idea as the loop Riley can already describe (learning record 0002) but applied wrongly at the step level - Riley knows the result goes back to the model, but not yet that the model can only ask, never act. Also worth watching: q6's answer showed M3 (automatic memory across sessions) as an added claim, even though Riley correctly rejected M3 as a wrong option in q1 - a misconception they can recognize from a list but still produce unprompted. Next session should re-trace a request step by step, naming who (model or program) does each step, to target M4 directly.
