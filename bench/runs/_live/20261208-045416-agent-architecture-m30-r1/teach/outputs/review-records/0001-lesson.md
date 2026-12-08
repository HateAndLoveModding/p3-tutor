# Review record: lesson 0001, context and memory

Reviewer: lesson-reviewer subagent, reading `drafts/lesson-0001-context-and-memory.html` fresh against objective O3 and the 30-minute request.

## 1. Technical correctness and facts
No findings. Every checkable claim (token-to-word ratio, context-window definition, context rot, the memory-tool quotes, pricing, RAG mechanics, Riley's own quiz 0001 answer) was traced to its cited source and matched; all links are live; all worked-example arithmetic (token estimates, Figure 1's token-budget bars) checks out; every quiz item has exactly one defensible answer.

## 2. Pedagogy and clarity
One finding: in Section 1's "What you need to know first" list and the first item of Section 2's list, the prior-knowledge items named real earlier content (learning records 0001 and 0002) but gave no link, unlike every other prior-knowledge item in the lesson, which does link (to `#s1`/`#s2` or similarly). Inconsistent within the lesson's own convention.
**Changed:** added links to `../learning-records/0001-what-a-language-model-does.md` and `../learning-records/0002-the-agent-loop.md` for the three affected items, matching the pattern used everywhere else.

## 3. Alignment with the learning goal
No findings. The three sections map cleanly onto the objective's three parts, no drift, titles match content, and the lesson starts from exactly the gap recorded in `NOTES.md` (knows the words "token" and "context window" but not what they limit or cost; has not met memory or retrieval).

## 4. Overall quality
No findings beyond the one above. Length estimated at roughly 3,800-4,000 visible words for 30 minutes, inside the 3,000-4,500 word target. No filler, no analogies, three figures (one per section), Check Yourself boxes within the 4-6 option range.

## Outcome
One finding, addressed by edit (added the three missing links). No findings were left unaddressed.
