# Plan: O3 Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory

Minutes requested: 30. Word aim: about 4,000 words (within the 3,000-4,500 word range for 30 minutes; kept toward the low-to-middle end per Riley's "as short as possible, but cover it fully" preference).

## Research report

**Primary source:** Claude Platform Docs, ["Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows). It is the official, current documentation for the exact model family this workspace builds against, it gives the precise definition of a context window and of what counts toward it, and it names "context rot" — the mechanism behind the lesson's central warning that a bigger window is not automatically better. Every other source either narrows one part of this (tokens, pricing, memory, retrieval) or extends it (the engineering blog, the memory tool docs), so it anchors the whole lesson.

### Section 1 — The context window: facts

1. A token is the unit a model actually processes text in; in English it is roughly 1.5 tokens per word, not one token per word. — [IBM: What is a context window?](https://www.ibm.com/think/topics/context-window)
2. The context window is all the text that goes into and comes out of one model call: the system prompt, every message, every tool definition and tool result, and the model's own output (including any internal "thinking"). — [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
3. Every token in the window is billed — input tokens and output tokens separately, at different per-million-token rates — so a longer prompt, a longer manual excerpt, or a longer tool result costs more on every single call that includes it. — [Claude Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
4. A bigger context window is not automatically better: as token count grows, the model's accuracy and recall degrade, a phenomenon Anthropic calls "context rot," partly because attention cost grows faster than linearly with the number of tokens. — [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [IBM: What is a context window?](https://www.ibm.com/think/topics/context-window)

### Section 2 — Kept between steps vs. between sessions: facts

1. In the agent loop (learning record 0002), every step is a separate call to the model. — prior lesson (O1/O2), restated here as the fact this section complicates.
2. Within one running session, "previous turns are preserved completely": the calling program automatically includes the whole transcript so far — every message, every tool call, every tool result — as input to each new call, so the model appears to carry information from step to step even though each call is independent. — [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
3. Nothing survives automatically once a session ends. The memory tool's own justification is that Claude needs a way to persist things "between sessions" specifically because that is not automatic: the tool "operates client-side... Your application runs them. You control where and how the data is stored." — [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
4. To make a fact available in a later, separate session, the program must write it to storage it owns (a database, a file) before the session ends, and explicitly load it back into a later call's input. Anthropic's own multisession pattern for long-running agents is exactly this: a session writes a progress log before ending, and "each new session opens by reading those memory files," restoring state without re-deriving it. — [Claude Docs: Memory tool, multisession pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)

### Section 3 — Retrieval and notes as memory: facts

1. A long document (a 15-manual library) is both too costly and too likely to trigger context rot to paste into every call in full — this is the direct consequence of Section 1's facts 3 and 4. — [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
2. Retrieval-augmented generation chunks the source documents, converts each chunk and the incoming question into embeddings (numeric vectors that capture meaning), and matches the question's embedding against the chunks' embeddings to find the closest ones. — [AWS: What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
3. Only the top matching chunks are added to that call's prompt — not the whole corpus — which keeps the token count (and so the cost and the context-rot risk) low regardless of how large the underlying manual library is. — [AWS: What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/); [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
4. Writing persistent notes (a memory file) is a different technique: the program itself writes a small, curated set of facts as it works — a progress log, a preference, a decision — and reads the whole thing back at the start of a later session, with no search step, because there are only a few, already-known facts to retrieve. — [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
5. Retrieval and notes solve different shapes of problem — "find the right needle in a haystack too big for context" versus "carry forward a small, known set of facts" — and a real agent typically uses both together, alongside compaction and sub-agents, rather than treating a large context window as a replacement for either. — [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)

### Misconceptions found

**M7 — "A bigger context window always gives a better answer."**
Right: more context can help, but only up to a point; accuracy and recall degrade as the window fills ("context rot"), so a bigger window mainly raises the ceiling on what *can* fit, not a guarantee that filling it helps.
Wrong: believing that stuffing in more text (e.g., the entire 40-page manual) can only help, never hurt.
Why: transformers pay a cost that grows faster than linearly with token count, and have less training experience with very long, context-wide dependencies, so irrelevant tokens actively compete with relevant ones for the model's attention.
Case: pasting a full 40-page laser-cutter manual to answer "what's the max material thickness?" buries the one relevant line in 39 pages of noise, versus sending just the specifications section.
Source: [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

**M8 — "A token is basically a word, so word count ≈ token count ≈ cost."**
Right: a token is roughly 1.5 English words' worth of text on average, and varies by content; cost and context usage must be estimated in tokens, not words.
Wrong: using a word count directly as a token count (e.g., assuming a 20,000-word manual uses about 20,000 tokens).
Why: models process sub-word pieces, not whole words, so common words may be one token while rare words or punctuation can be several.
Case: a 20,000-word manual is closer to 30,000 tokens, not 20,000 — a 50% underestimate that would under-budget cost for a small-budget project.
Source: [IBM: What is a context window?](https://www.ibm.com/think/topics/context-window).

**M9 — "Since every step is a separate model call (O1/O2), the model forgets everything step-to-step within one session."**
Right: within a session, the calling program automatically resends the whole transcript so far on every call, so the model has access to every earlier step's result without anyone doing extra work.
Wrong: thinking the separate-call fact from the agent loop (learning record 0002) means information from step 2 is gone by step 3 unless something special is done.
Why: "separate call" describes how the model is invoked, not what's in that call's input; the program, not the model, is what carries the transcript forward, and it does so by default within one session.
Case: in one booking conversation, the model's 3rd call already has the calendar result from its 1st call's tool use, because the program included it — no extra memory step was needed.
Source: [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).

**M10 — "The assistant automatically remembers facts from a student's earlier, separate session."** (Riley's own answer to quiz 0001 q6, submission s1, claimed the model "remembers on its own which tool it picked for questions like that in earlier sessions" — ungraded, but a live example of this exact error.)
Right: a new session starts with none of an earlier session's transcript; a fact is available again only if some earlier session wrote it to storage the program owns, and this session's program loads it back in as part of the model's input.
Wrong: assuming the model (or "the assistant," loosely) just knows things from before because it answered a similar question previously.
Why: the model itself holds no state between separate calls once a session's run is over; everything it "knows" at any moment is only what's in that call's input text, never a standing memory of past runs.
Case: a student finishes laser-cutter training on Monday (saved to a database by a tool call); on Thursday, in a new conversation, the assistant must call check_training_record again — it does not already "recall" Monday, because nothing automatically carried the fact from one session into the next.
Source: [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).

**M11 — "With a big enough (or 1M-token) context window, you can just paste the whole manual library in every call instead of building retrieval."**
Right: context windows have grown, but pasting everything still costs tokens on every call and still risks context rot; retrieval keeps the per-call cost and the irrelevant-text problem both small regardless of how big the underlying library grows.
Wrong: treating "the window is big enough to fit it" as "therefore it's fine to put it there every time."
Why: cost is per-token, every call, forever, while retrieval's cost is roughly fixed (a cheap embedding lookup) no matter how large the manual library gets; and a huge window still suffers context rot on a question whose answer is one sentence out of thousands.
Case: 15 machine manuals might fit inside a 1M-token window, but sending all of them for a one-line safety question costs far more per call than retrieving the 2 relevant chunks, and the extra 14 manuals' worth of irrelevant text is exactly what context rot degrades accuracy with.
Source: [Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [AWS: What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/).

**M12 — "Retrieval and writing persistent notes are the same technique."**
Right: they solve different shapes of problem and work differently — retrieval searches a large, mostly fixed corpus for the few parts relevant to one question (by embeddings and similarity); notes are a small, curated, hand-written set of facts the program itself decided to save, with no search needed to read them back.
Wrong: treating "save it so the assistant can use it later" as one single mechanism, whether the "it" is a 300-page manual or a one-line preference.
Why: a manual is too large to read back in full and mostly irrelevant to any one question, which is exactly what retrieval is built for; a student's preference or a session's progress log is small and already fully known, so retrieval's search step is unneeded overhead — a direct read of a small file is simpler and cheaper.
Case: finding the CNC safety procedure in a 40-page manual needs retrieval (search for the relevant chunk); remembering that a specific student prefers left-handed grips needs only a note (write it once, read the whole small note back later) — using retrieval for the second case, or trying to hold the whole manual as "notes" for the first, both solve the wrong problem.
Source: [Claude Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool); [Anthropic: Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

## Lesson plan

**The win:** By the end of this lesson, Riley can decide, for any piece of information the makerspace assistant needs, whether it belongs in the running context, in a saved note, or behind retrieval — and estimate roughly what that choice costs in tokens. This is the mission's third success criterion directly: "I can decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual."

**Sections, in order (each needs the one before it):**
1. The context window — needs: O1/O2 (a model only sees the text it's given; the agent loop). Nothing later makes sense without knowing what "context" holds and costs.
2. Kept between steps vs. between sessions — needs: Section 1 (tokens/cost/context rot) and O1/O2 (every step is a separate call). Explains why "just keep everything in context forever" breaks down across sessions.
3. Retrieval and notes as memory — needs: Sections 1 and 2 (why a big manual can't just live in context, and why cross-session facts need deliberate storage). Gives the two concrete techniques for the gap Section 2 opens up.

### Pre-quiz

**Q1 (Section 1).** Your makerspace assistant's model has a 200,000-token context window; the running conversation already uses 150,000 tokens. What's the safest assumption about adding the full 300-page laser-cutter manual (about 180,000 tokens) to this call?
- a) It will fit fine — context windows just hold raw text, so size doesn't matter much. *Wrong: 150,000 + 180,000 = 330,000 > 200,000; it would not fit, and this also ignores that size always matters for cost and accuracy.*
- b) It won't fit, and even if it did, it would cost more and could make the model less accurate on this question, not more. **Correct** — combines the token-budget fact and context rot.
- c) It will cost nothing extra, since reference text is "free" once the window is big enough. *Wrong: every token is billed, always (M8/fact 3).*
- d) It will fit, because a context window only counts the user's own words, not instructions or tool results. *Wrong: everything in the request counts toward the window (fact 2).*

**Q2 (Section 2).** A student completes laser-cutter training Monday (a tool call saves it to a database). Thursday, in a brand-new conversation, they ask to book the laser cutter. Before any tool is called in Thursday's conversation, what does the model already know about Monday's training?
- a) Nothing — the model has no memory of Monday unless the program calls a tool to fetch the saved record and puts it into this call's input. **Correct.**
- b) It remembers automatically, because the same model answered both conversations. *Wrong: this is M10 exactly — the model holds no state between separate sessions.*
- c) It remembers the student's name but not the training result, because names are kept in a separate short-term cache. *Wrong: no such cache exists; nothing is kept unless deliberately saved and reloaded.*
- d) It forgets Monday's result but still remembers every message from earlier in Thursday's own conversation, because sessions share one long window. *Wrong: sessions do not share a window; this conflates the within-session carry-forward (fact 2) with the separate, cross-session case.*

**Q3 (Section 3).** The assistant must answer questions from 15 machine manuals (too much to fit in context every call) and must remember that one student prefers left-handed tool grips, across visits. Which setup fits both needs?
- a) Retrieval over embedded manual chunks for manual questions, plus a small saved note for the student's preference. **Correct.**
- b) One giant prompt with all 15 manuals pasted in every call, so nothing ever needs to be looked up. *Wrong: M11 — ignores cost and context rot.*
- c) A single memory file storing the full text of all 15 manuals, re-read in full every session. *Wrong: M12 — a note is for a few known facts, not a large searchable corpus.*
- d) Semantic search over the student's past conversations to recall their grip preference, with no manual lookup at all. *Wrong: misapplies retrieval's search machinery to a single already-known fact, and drops the manual need entirely.*

### Section 1: The context window

**Learning goals**
- Define a token and a context window.
- Estimate roughly how many tokens a given amount of text uses.
- Explain why both cost and accuracy can get worse as the context window fills, not just better.

**Prior knowledge**
- A model only "knows" what it learned in training plus the text it's given (O1, learning record 0001) — the context window is exactly "the text it's given."
- The agent loop calls the model repeatedly with tool results fed back in (O1/O2, learning record 0002) — each of those calls is bounded by the same context window.

**Small pieces, in teaching order**
1. A token is the unit of text a model actually processes — roughly 1.5 tokens per English word, not one token per word.
2. The context window is everything in one model call: system prompt, every message, every tool definition and result, and the model's own output.
3. Every token in the window is billed, input and output separately — so size always costs money, every call.
4. A bigger window is not automatically a better one: accuracy and recall degrade as token count grows ("context rot"), so more text can hurt as easily as help.

**Important steps**
- Count (or estimate) the tokens in what you're about to send: prior turns + tool results + new text.
- Ask whether every one of those tokens is actually needed to answer this question.
- Remember that "it fits" and "it's worth including" are two different questions.

**Worked example.** The assistant gets: "What's the maximum material thickness the laser cutter can cut?" The laser cutter's manual is 40 pages, about 20,000 words. Using roughly 1.5 tokens/word, that's about 30,000 tokens, not 20,000 — already a reminder that word count underestimates token count. Sending the entire manual costs for all 30,000 input tokens, every single time any student asks any laser-cutter question, on top of 39 pages the model has to search through to find one line, risking context rot on a straightforward lookup. Sending just the "Specifications" section (about 300 words, ~450 tokens) costs a fraction as much and puts only the relevant text in front of the model.

**Diagram.** A stacked bar labeled "one model call's context window," with blocks for system prompt, tool definitions, conversation so far, and tool results, next to two comparison bars: "whole 40-page manual (~30,000 tokens)" and "Specifications section only (~450 tokens)," with a token-to-cost scale beneath both.

**Common Mix-Ups**
- M7: bigger context ≠ automatically better (context rot) — see Research report.
- M8: a token ≠ a word (~1.5 tokens/word in English) — see Research report.

**Check Yourself:** Which statement about tokens and context windows is correct?
- a) A token is usually a whole word, so word count and token count are about the same. *Wrong — M8.*
- b) Doubling the text sent roughly doubles the token count and cost, and can also make the model less accurate at finding the right fact in it. **Correct.**
- c) Only the user's typed question counts toward the context window; tool calls and the model's answer are free. *Wrong — everything in the request and response counts.*
- d) A larger context window guarantees better answers, since the model has strictly more to draw on. *Wrong — M7.*

### Section 2: Kept between steps vs. between sessions

**Learning goals**
- Tell what the assistant keeps automatically within one running session from what must be deliberately saved to survive between sessions.
- Explain why the model still seems to "remember" the last step despite every step being a separate call.
- Decide what the makerspace assistant must explicitly save between a student's visits.

**Prior knowledge**
- Every step of the agent loop is a separate model call (O1/O2, learning record 0002) — this section's whole question is what that separateness does and doesn't erase.
- Tokens, the context window, and cost from Section 1 — what gets resent each call is exactly what fills that window.

**Small pieces, in teaching order**
1. Each step calls the model separately (already known from O1/O2) — but the program decides what goes into that call's input.
2. Within one session, the program resends the entire transcript so far — every message, tool call and tool result — into every new call, so earlier steps' results are automatically present later in the same session.
3. The model itself holds no memory once a call ends; it only ever "knows" what's in that call's input text.
4. Once a session's run stops, that transcript is gone — nothing survives automatically into a new, separate session.
5. To make a fact available again later, some earlier session has to write it to storage the program owns, and a later session's program has to load it back in as input text.

**Important steps**
- Ask: are we still inside the same running session? If yes, the full history is already there for free.
- If this is a new session, ask: was this fact ever written to storage, and does this session's code read it back in?
- If neither, the assistant will not "know" it, no matter how obvious it seems.

**Worked example.** A student finishes laser-cutter training on Monday. The assistant's tool call writes `training_complete: laser_cutter` to a training-records database — step 2 of that Monday session. Later in that same Monday session, if the student asks a follow-up question, the model's next call already includes that earlier tool result, because the program resent the whole transcript — no extra work needed. On Thursday, a new conversation starts: a different student (or the same one) asks to book the laser cutter. This is a new session with an empty transcript. The model does not already know about Monday — the assistant's program must call `check_training_record(student_id)` again, which reads the database row Monday's session wrote, and only then does this Thursday call "know" the fact, because it is now sitting in this call's input text.

**Diagram.** Two labeled timelines side by side. Timeline A ("Monday, one session"): three boxes (step 1 question, step 2 tool call + result, step 3 answer) connected by arrows all labeled "resent automatically." Timeline B ("Thursday, new session"): one box, empty, with a dashed arrow coming in from a small database icon labeled "training_records," captioned "only arrives if a tool call reads it back in."

**Common Mix-Ups**
- M9: separate calls (O1/O2) do not mean step-to-step forgetting within a session — the program resends the transcript automatically — see Research report.
- M10: the model does not automatically remember facts from an earlier, separate session — see Research report (includes Riley's own quiz 0001 answer as the concrete case).

**Check Yourself:** Why does the model seem to "remember" a tool result from two steps ago, later in the same conversation, even though each step is a separate model call?
- a) Because the model keeps an internal memory of the conversation across calls. *Wrong — M10-style error; the model itself holds no state.*
- b) Because the program resends the entire transcript so far, including that tool result, as input to every new call in this session. **Correct.**
- c) Because tool results are cached on the server and auto-attached to any future conversation with that user. *Wrong — no such cross-session cache exists by default.*
- d) Because the agent loop's step limit (learning record 0002) also acts as a memory limit, keeping old steps available. *Wrong — a stopping condition and keeping history are unrelated.*

### Section 3: Retrieval and notes as memory

**Learning goals**
- Explain how retrieval finds the right page of a long manual without loading the whole manual.
- Tell retrieval apart from writing persistent notes, by what each is good for.
- Decide which one (or both) the makerspace assistant needs for a given task.

**Prior knowledge**
- Section 1: why pasting a whole long document into context every call is costly and risks context rot.
- Section 2: why a fact from an earlier session needs to be deliberately saved and loaded back in.

**Small pieces, in teaching order**
1. A 15-manual library is both too costly and too likely to trigger context rot to send in full on every call — the direct problem Sections 1 and 2 leave open.
2. Retrieval-augmented generation chunks the manuals into small pieces, and converts each chunk and the incoming question into embeddings — numeric vectors that capture meaning.
3. The question's embedding is compared against the chunks' embeddings to find the closest matches — this is how it matches meaning, not just exact words.
4. Only the top matching chunks are added to that call's prompt, keeping cost and context-rot risk low no matter how large the manual library is.
5. Writing persistent notes is different: the program writes a small, curated set of facts itself (a preference, a decision, a progress log) and reads the whole thing back later, with no search needed.
6. Retrieval and notes solve different shapes of problem — "find the needle in a haystack" versus "carry forward a few known facts" — and a real agent typically needs both.

**Important steps**
- For a question against a large document set: chunk once in advance, embed the question at query time, retrieve the top matches, add only those to the prompt.
- For a small, already-known fact that should survive a session: write it to a note/memory file before the session ends, and read that file back at the start of the next one.
- Don't use search machinery for a fact you already have, and don't use a note for a corpus too big to fit in one.

**Worked example.** A student asks the assistant, "What's the safety procedure if the CNC router's bit breaks mid-cut?" The assistant cannot hold all 15 machine manuals in context every call (Section 1's cost and context-rot facts). Instead: the manuals were chunked in advance into paragraph-sized pieces and embedded once; now, the question is embedded, compared against those chunk embeddings, and the 2 closest chunks — both from the CNC manual's safety section — are retrieved and added to the prompt (about 400 tokens, instead of all 15 manuals). Separately, suppose this same student told the assistant last month, "I'm left-handed — please default to the left-handed grip adjustment." That's one small, already-known fact, not something to search for: the program wrote it to the student's memory file at the end of that session, and today's session reads that file back in directly, with no embedding search involved.

**Diagram.** Two side-by-side flows. Left, "Retrieval": Manuals (stack of pages) → chunked → embedded → vector store; Question → embedded → compared → top-2 chunks → added to prompt. Right, "Notes": a small file icon labeled "student #482: left-handed grip" with one arrow straight into "session start," no search step shown.

**Common Mix-Ups**
- M11: a bigger (even 1M-token) context window doesn't remove the need for retrieval — cost and context rot are per-call, every call — see Research report.
- M12: retrieval and notes are not the same technique — one searches a large corpus, the other reads back a few known facts — see Research report.

**Check Yourself:** The makerspace's model budget is small. Which design best balances cost and finding the right manual page?
- a) Retrieve the few manual chunks whose embeddings best match the question, and send only those to the model. **Correct.**
- b) Send the entire manual every time a question mentions that machine, so nothing is ever missed. *Wrong — M11.*
- c) Store the whole manual as a memory file and have the model re-read it from the start of every session. *Wrong — M12.*
- d) Skip retrieval entirely and rely on the model's training data to answer manual questions. *Wrong — ties back to O1: the model only knows training data plus given text, and these specific manuals were never in its training data.*
- e) Have the assistant guess the page number from the question's wording alone, without comparing meanings. *Wrong — misses the embedding/semantic-matching step that lets retrieval match meaning, not just exact words.*

### Main points

- A context window is all the text one model call sees and produces; every token in it is counted and billed.
- A token is roughly 1.5 English words, not one word — estimate cost in tokens, not words.
- A bigger context window is not automatically better: accuracy and recall degrade as it fills ("context rot").
- Within one running session, the program automatically resends the whole transcript each call, so steps appear to "remember" each other for free.
- Nothing survives into a new, separate session unless some earlier session wrote it to storage and this session's program reads it back in.
- Retrieval chunks and embeds a large document set so a question can pull in just the relevant pieces, instead of the whole thing.
- Persistent notes are a different, simpler technique for a small set of already-known facts that must survive across sessions.
- A real assistant usually needs both retrieval (for the manuals) and notes (for session-to-session facts like training status), not one instead of the other.

## Word budget

| Part | Words |
|---|---|
| Opening: the win and why it matters for the mission | 130 |
| Pre-quiz: one question per section, stem and options | 180 |
| Section 1: The context window | 1,150 |
| Section 2: Kept between steps vs. between sessions | 1,150 |
| Section 3: Retrieval and notes as memory | 1,150 |
| Main points | 130 |
| Go further and closing | 120 |
| **Total** | **~4,010** |

Within each ~1,150-word section:

| Part | Words |
|---|---|
| Title, learning goals, prior knowledge | 120 |
| General idea (small pieces explained) | 320 |
| Important steps | 135 |
| Worked example, with its diagram's caption | 340 |
| Common Mix-Ups box (two mix-ups) | 160 |
| Check Yourself box, stem and options | 75 |
