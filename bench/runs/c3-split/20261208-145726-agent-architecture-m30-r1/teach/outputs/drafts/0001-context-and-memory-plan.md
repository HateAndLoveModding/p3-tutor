# Plan: O3 Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.

Minutes: 30. Word aim: about 4,200 visible words (140/min x 30).

## Research report

**Primary source:** [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows). It is the single clearest, currently-maintained primary-vendor explanation of what a context window is, exactly what counts toward it (system prompt, every message, tool results, tool definitions, the output itself), how it grows turn by turn, and what happens on overflow — which is precisely Section 1's and part of Section 2's content, from the people who build the thing. It is paired with Anthropic's [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) for the memory/retrieval/notes material in Sections 2 and 3.

### Section 1 — The context window

Facts and sources:
- A token is the model's unit of text — a character, part of a word, a whole word, or punctuation — not the same thing as a word. OpenAI's rule of thumb: 1 token ≈ 0.75 words of English (100 tokens ≈ 75 words). Source: [OpenAI Help — What are tokens and how to count them?](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- Anthropic gives the inverse ratio for Claude models: roughly 0.555 words per token (≈1.8 tokens per word), confirming the word:token relationship is model-specific, not fixed. Source: search summary of [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) (word ratio figure) — used descriptively, not as the lesson's load-bearing citation; the context-windows page itself is the load-bearing cite for window mechanics.
- The context window is "all the text a language model can reference when generating a response, including the response itself" — a fixed maximum token count per request, shared between input and output, not the model's training data. Source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- What counts toward it in a single call: the system prompt, every message (including tool results, images, documents), the tool definitions given to the model, and the output the model generates for that turn. Source: same, "Everything in the request counts toward the context window" passage.
- Progressive accumulation: as an agent's loop runs, each turn's input is all previous conversation history plus the new message/tool result, and that turn's output becomes part of the next turn's input — so the window fills turn by turn. Source: same page, "Progressive token accumulation" / "Input-output flow".
- Cost and latency consequence: because the *whole* accumulated history is resent as input on every call (not just the newest message), and providers price per input and output token, a long-running agent's cost per step grows as its context grows, and bigger calls take longer to process. Source: same page (input/output token accounting) plus [OpenAI Help — What are tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) ("input, cached input, and output tokens can have different prices").
- Overflow consequence: if the input alone already exceeds the window, the API rejects the request; if accumulated input+output would exceed it mid-generation, the model's answer is cut short. Source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), "Context window overflow behavior".
- A bigger window is not simply better: accuracy and recall degrade as token count grows ("context rot"), so curating what is in context matters as much as how much space there is. Source: same page, citing [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

Misconceptions:
- **M7 (new).** *Wrong:* a token is basically the same thing as a word, so word counts predict token/cost limits. *Right:* a token is a smaller, model-specific chunk — roughly 0.75 words per token for English in OpenAI's models, and the ratio differs by model and language. *Why it matters:* estimating "the manual is 20,000 words so it needs 20,000 tokens" undercounts by roughly 30%, which matters when budgeting against a fixed window or a per-token price. *Case:* a 12-page machine manual section with about 6,000 words costs roughly 8,000 tokens of context, not 6,000 — a mismatch that can push a request over budget in a tight-budget assistant. Source: [OpenAI Help — What are tokens and how to count them?](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- **M8 (new).** *Wrong:* at each step of the loop, the assistant only "pays" for the newest message or tool result, since that is the only new text. *Right:* every call resends the entire accumulated history as input, so cost per call keeps growing across a run, not just the final total. *Why it matters:* directly affects Riley's small model budget — a 10-step booking conversation costs far more than 10x a single short question, because step 10 resends everything from steps 1-9 too. *Case:* the assistant's loop calls check_calendar, then search_manuals, then check_training_record before answering; by the 4th model call, the input includes the system prompt, the student's question, and all three tool results from before — all billed again as input tokens. Source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), "Progressive token accumulation" and overflow/billing sections.

### Section 2 — What persists between steps vs. between sessions

Facts and sources:
- Within one agent run, the agent loop already taught (learning record 0002) appends each tool's result onto the growing context before the next model call — this is exactly the "progressive accumulation" mechanic from Section 1, now viewed as what makes one tool result visible to the next step. Source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); quiz 0001 q5/key already establishes "the result goes back to the model as part of its next input."
- Across sessions, nothing persists automatically: "without intervention, nothing automatically persists... agents need deliberate strategies to maintain coherence beyond a single context window." A new session starts with an empty context unless the surrounding program deliberately feeds it something. Source: [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- The deliberate mechanism is external storage: the program (or the agent, given a tool for it) writes facts to a durable store — a file or database — outside the context window, and a later session's setup step reads that store back into context before the loop starts. Source: same article, describing the "memory tool" as "a persistent, structured store outside the active context window where agents can write and retrieve information across sessions," and Claude's docs tip on designing "state artifacts so that context recovery is fast when a new session starts" ([Context windows — context awareness section](https://platform.claude.com/docs/en/build-with-claude/context-windows)).
- Deciding what to persist is a design choice, not a given: persist facts that are small, durable, and needed at the start of many future sessions (a student's training record); do not try to persist large reference material that is cheaper to fetch fresh each time it is needed (a manual) — that is Section 3's job via retrieval. Source: synthesis of the two sources above, applied to Riley's mission (MISSION.md).

Misconceptions:
- **M3 (reuse).** *Wrong:* an agent automatically remembers every earlier conversation it has had — already flagged in quiz 0001/key 0001 as a wrong-answer distractor for "what makes something an agent." *Right:* nothing survives past the end of a session unless the program explicitly writes it to storage and reads it back; the loop structure that makes something an agent has nothing to do with cross-session memory. *Why it matters:* a design that assumes the assistant "just remembers" a student's prior visit will silently fail — the student has to be re-asked or the record has to be looked up every time, unless someone built that lookup. *Case:* a student who completed laser-cutter training last month asks the assistant to book time; if there is no persisted training record, the assistant has no way to know this unless it re-checks a stored record (Section 3) — it does not "recall" the earlier conversation. Source: `keys/0001.json` q1 distractor "b" → M3; confirmed by [Anthropic — Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- **M9 (new).** *Wrong:* if the context window were just big enough, the agent would not need separate persistence — a big enough window is itself a kind of long-term memory. *Right:* window size only affects how much a *single session's* context can hold; it has no bearing on what happens after the session ends, because each new session's context starts empty regardless of how large the window is. *Why it matters:* this directly extends M3 and connects back to Section 1's facts about the window — conflating "big window" with "persistent memory" leads to skipping the deliberate storage step Section 2 teaches. *Case:* even on a 1-million-token window, a fresh booking conversation that starts tomorrow begins with zero tokens of today's conversation in it — the size of the window changes nothing about that. Source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) ("working memory," not storage) plus [Anthropic — Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

### Section 3 — Retrieval and notes as memory

Facts and sources:
- Two practical patterns give an agent memory beyond the raw window: retrieval (pull just the relevant piece of a large stored document into context on demand) and notes/summaries (write out small durable facts to a store and read them back later). Source: [Anthropic — Effective context engineering for AI agents]: "just-in-time" retrieval using lightweight identifiers, plus the memory-tool pattern of writing/reading structured notes across sessions.
- Retrieval mechanics (RAG — retrieval-augmented generation): a large document is split into chunks small enough for an embedding model's own limits; each chunk is converted into an embedding (a numeric vector capturing its meaning) and stored in a vector store alongside the original text; at query time the question is embedded the same way and a similarity search returns the top-k most relevant chunks, which are the only part pasted into context. Source: [Databricks — End-to-End RAG Workflow](https://www.databricks.com/blog/rag-workflow).
- Chunk size is a real design tradeoff: chunks too small lose surrounding context; chunks too large dilute the specific relevant passage — both hurt retrieval quality. Source: same, Databricks RAG workflow article.
- Retrieval's payoff: it lets an agent work with documents far larger than any context window could hold directly, and it is far cheaper per request than pasting the whole document into every call, because only the relevant chunk(s) are billed as input tokens. Source: synthesis of Databricks chunking rationale plus Section 1's per-token cost facts.
- Notes/summaries mechanics: the agent or the surrounding program writes a short, durable fact or summary to external storage — a file, a database row — at the point it is learned or confirmed, and a later session's setup reads it back into the new session's otherwise-empty context. Source: [Anthropic — Effective context engineering], memory-tool description and the Pokémon example of an agent writing strategic notes read back after a context reset.
- Choosing between the two: retrieval suits large, rarely-changing reference material queried with unpredictable questions (machine manuals); notes/a small database suit small structured facts that change occasionally and are needed at the start of many future sessions (a student's training status, in-progress booking details). The two combine in one assistant: search_manuals as a retrieval tool, check_training_record as a notes/database read.

Misconceptions:
- **M4 (reuse).** *Wrong:* when the assistant "searches the manual," the model itself reads through the whole document the way a person would skim it. *Right:* a program (or embedding-search tool) outside the model does the chunking, embedding, and similarity search; the model only ever sees whatever chunk(s) that search hands back, exactly the same division of labor already taught for tool calls in general (the model requests, the program executes). *Why it matters:* believing the model "reads" the manual leads to skipping chunking/embedding infrastructure and expecting the model to somehow know the whole document from a single reference to it. *Case:* search_manuals("laser cutter", "lens cleaning") does not hand the model the whole laser-cutter manual; a program embeds the query, finds the one or two chunks whose embeddings are closest to it, and returns only that text. Source: [Databricks — RAG Workflow]; `keys/0001.json` q2/q6 rationale already establishes the model-vs-program division for tools generally (M4).
- **M10 (new).** *Wrong:* retrieval by similarity search is exhaustive — if the answer is in the manual, retrieval will always find it. *Right:* retrieval can miss or return the wrong chunk because of imperfect chunking, a mismatch between how the question is phrased and how the manual's text is phrased, or because the knowledge base is missing the fact outright; Databricks calls poor retrieval "the most common RAG failure mode." *Why it matters:* an assistant that silently returns "no training needed" because the right manual sentence sits in a chunk that was never retrieved is a worse failure than it looks, since nothing flags the miss. *Case:* a safety warning that spans the end of one chunk and the start of the next may not score as the top match for either chunk individually, so a question asking specifically about it can retrieve neither. Source: [Databricks — End-to-End RAG Workflow](https://www.databricks.com/blog/rag-workflow), "Important Limitation" / "poor retrieval quality is the most common RAG failure mode."

## Lesson plan

**The win:** By the end of this lesson, Riley can decide, for any piece of information the makerspace assistant needs (today's question, a manual passage, a student's training status), whether it belongs in the running context, should be fetched by retrieval, or should be written out as a persisted note — and can say why, in terms of the context window's size and cost. This directly serves the mission line: "I can decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual."

### Pre-quiz (one question per section)

**Q1 (Section 1 — context window).** The makerspace assistant's system prompt, the student's question, and three tool results are all sitting in the model's input for its fourth call in a run. What single fixed limit constrains how much of this the model can use, combined with its own answer?
- a) The number of tools the assistant has defined — *wrong, tempting if "window" is confused with "toolset size"; the count of tools affects the tool-definition text in context, not the window's limit itself.*
- b) The context window: a fixed maximum token count shared by everything sent in and the output generated — *correct; this is exactly how Claude's docs define it.*
- c) The length of the system prompt alone — *wrong; the system prompt is only one part of what counts toward the window, not the whole limit.*
- d) The number of previous sessions the assistant has had with this student — *wrong, and it also assumes session-to-session memory, which Section 2 shows is not automatic (M3).*

**Q2 (Section 2 — persistence).** A student booked laser-cutter time last week in a separate conversation. Today they open a new conversation and ask to book again. What does the assistant's context contain about last week's conversation when today's session starts, by default?
- a) The full transcript of last week's conversation, since agents remember every past conversation — *wrong, M3: this is the misconception already flagged in quiz 0001.*
- b) A short summary the model generated on its own at the end of last week's session — *wrong; nothing is generated or kept unless the surrounding program is built to do it; the model does not do this unprompted.*
- c) Nothing, unless the program deliberately wrote something to storage last week and reads it back today — *correct.*
- d) Nothing from last week, but today's context window is large enough to hold the whole relationship with this student going forward — *wrong, M9: window size does not create persistence.*

**Q3 (Section 3 — retrieval and notes).** The assistant needs to tell a student whether they're cleared to use the laser cutter. Which approach fits that need best, and why?
- a) Paste the entire training-records spreadsheet into context on every request, so the model can look anyone up — *wrong; wastes tokens/cost on a small, structured fact for one student (misses the point of notes/retrieval choice).*
- b) Have the model recall the student's status from an earlier conversation it had with them — *wrong, M3 again; the model has no automatic memory of earlier conversations.*
- c) Look up a small persisted record for that one student (a notes/database read) rather than retrieving it from the manual or re-deriving it — *correct; a small, durable, structured fact is exactly what notes/persisted records are for.*
- d) Run a retrieval search over the machine manuals for "training status" — *wrong; training status is a per-student fact, not something written in the manuals that retrieval over manual text would find.*

### Section 1: The context window

**Learning goals:**
- Tell a token apart from a word, and estimate roughly how many tokens a piece of text costs.
- State what the context window is and what counts toward it at a given step.
- Explain why a growing context window drives up both cost and latency in an agent run.

**Prior knowledge:**
- A language model's only inputs are its training plus the text it is given (learning record 0001) — the context window is exactly "the text it is given," made precise.
- The agent loop: the model picks an action, it runs, the result comes back, and this repeats (learning record 0002) — Section 1 looks inside one of those repeats.

**Small pieces, in order:**
1. A token is the model's unit of text (a character, part of a word, a whole word, or punctuation) — not the same as a word; roughly 0.75 words per token for English.
2. The context window is a fixed maximum token count per request: "working memory" for one call, not the model's training data.
3. What counts toward it: the system prompt, every message including tool results, the tool definitions, and the output the model writes.
4. In an agent run, this accumulates turn by turn: each new tool result is added, and nothing already in context is dropped unless something is built to drop it.
5. Providers price per input and output token, and every call resends the whole accumulated history as input — so cost per step grows across a run, and so does processing time.
6. Overflow: if the input alone exceeds the window the request is rejected; if generation would cross the limit mid-answer, the answer is cut short.
7. Bigger is not simply better: accuracy and recall degrade as token count grows ("context rot"), so what is kept in context matters, not just how much room there is.

**Important steps:** (how to size up any context at a glance)
- Identify every piece currently sent on a call: instructions, tool defs, conversation so far, latest tool result.
- Estimate its token cost (words ÷ 0.75, roughly) rather than assuming words = tokens.
- Note that this whole total, not just the newest piece, is what gets billed and capped every single call.

**Worked example (makerspace assistant, tied to mission):**
A student asks the assistant whether the laser cutter is free tomorrow and whether they need training. By the time the model is called for the fourth time in this run, its input contains: the system prompt describing the assistant's role and tools (maybe 300 tokens), the student's question (20 tokens), and the results of check_calendar, search_manuals, and check_training_record appended one after another (each a few hundred tokens — the manual-search result alone could be a 500-word chunk, roughly 670 tokens). None of this is dropped between calls. Every one of those tokens is resent and billed again at call four, even though only the newest tool result is actually new information. If search_manuals had instead returned the whole manual section (6,000 words, ~8,000 tokens) rather than one relevant chunk, a single call could already approach a smaller model's window and cost many times more — this is exactly why Section 3's retrieval step returns a chunk, not the whole document.

**Diagram:** a horizontal bar labeled "context window (fixed size)," filling left to right in four stacked segments — system prompt, question, tool result 1, tool result 2 — with a dashed line marking the window's limit near the right edge, and a caption noting that call 4 bills for every segment, not just the newest one.

**Common Mix-Ups box:**
- M7: tokens are not words; a word-count estimate of a manual chunk's cost will run short by about 30%.
- M8: cost is not just "what's new this step"; every call resends and bills the entire accumulated history, so a 10-step run costs much more than 10 single-step calls.

**Check Yourself:** The assistant's run so far has used 1,200 tokens of system prompt and history. The next tool result adds 400 tokens, and the model's answer will take about 150 tokens. Roughly how many tokens will this next call need to fit within the window?
- a) 400 (just the new tool result) — wrong, ignores that history is resent.
- b) 550 (tool result + answer only) — wrong, same reason.
- c) 1,750 (prior history + new result + answer) — correct: everything accumulated plus the new piece and the output all count.
- d) 150 (just the model's output, since that's the only new thing it generates) — wrong, confuses "what the model writes" with "what counts toward the window."

### Section 2: What persists between steps vs. between sessions

**Learning goals:**
- Distinguish what carries forward automatically within one agent run from what does not carry forward once a session ends.
- Explain why cross-session memory must be built deliberately, never assumed.
- Decide, for a given fact, whether it is worth persisting between sessions.

**Prior knowledge:**
- Section 1's facts about the context window and what accumulates in it turn by turn.
- The agent loop's result-goes-back-to-the-model mechanic (learning record 0002; quiz 0001 q5).

**Small pieces, in order:**
1. Within one run, each tool result is appended to the growing context before the next model call — this is Section 1's accumulation, viewed as what carries a result from one step to the next.
2. A "session" ends when that run's loop stops; at that point its accumulated context exists only in that run.
3. By default, nothing from one session's context is available to the next session: a new session starts with an empty context, no matter how the previous one ended.
4. Anything that must be available next time has to be written, by the program (or an agent tool built for it), to storage outside the context window — a file or a database row — and read back in when the next session starts.
5. Deciding what to persist is a choice: persist small, durable facts needed at the start of many future sessions; don't try to persist large reference material better fetched fresh (Section 3).

**Important steps:** (deciding whether something needs to persist)
- Ask: will a future session need this fact before it can even start reasoning about a new request?
- If yes, and it's small and changes rarely, write it to durable storage now, and read it back at the start of the next relevant session.
- If it's large or best looked up only when actually needed, don't persist it — retrieve it on demand instead (Section 3).

**Worked example (makerspace assistant, tied to mission):**
A student completes laser-cutter training on Monday; call it "session A." On Thursday they open a new conversation to book time; call it "session B." Session B's context starts empty — it does not contain Monday's conversation, no matter how long Monday's conversation was or how big the context window is. If the training completion was never written anywhere outside session A's context, the assistant on Thursday has no way to know it happened, and would have to ask the student again or wrongly deny the booking. The fix: at the end of session A (or the moment training is confirmed), the program writes a record — student id, machine, date — to a small persisted store (a file or database row). At the start of session B, before the loop even begins, the program reads that student's record and puts the relevant line ("trained: laser cutter, 2026-12-01") into session B's fresh context. That one line is cheap to carry forward; the full transcript of Monday's conversation would not be.

**Diagram:** two side-by-side boxes, "Session A" and "Session B," each with its own context window bar reset to empty at the box's left edge; an arrow from a small box labeled "training record (file/db)" sitting between them into the start of Session B's bar, with "Session A's full context" shown fading out and not connecting to Session B at all.

**Common Mix-Ups box:**
- M3: an agent does not automatically remember every past conversation; quiz 0001 already flagged this as wrong. Session B has no access to session A's transcript unless something was explicitly saved and reloaded.
- M9: a bigger context window does not create persistence across sessions; window size only changes how much one session can hold, and every new session's window still starts empty.

**Check Yourself:** The assistant books equipment time in session A. In session B, three days later, the same student asks to check their booking. Which statement is correct?
- a) The assistant will recall the booking because it's an agent, and agents remember prior interactions — wrong (M3).
- b) The assistant will recall the booking only if session A's booking was written to persisted storage (e.g., the calendar system or a booking record) and session B reads it back — correct.
- c) The assistant will recall the booking only if session B's context window is large enough — wrong (M9).
- d) The assistant can never know about session A's booking, since nothing can cross between sessions — wrong; it can, but only via deliberate persistence, not automatically and not "never."

### Section 3: Retrieval and notes as memory

**Learning goals:**
- Explain how retrieval finds and returns the relevant piece of a large document instead of the whole thing.
- Explain how notes/summaries carry small durable facts across sessions.
- Choose which of the two fits a given piece of information the assistant needs.

**Prior knowledge:**
- Section 1: tokens, the window, and why pasting a whole document into context is costly.
- Section 2: nothing persists across sessions unless written out and read back deliberately.
- The model-requests/program-executes split from tool calling (quiz 0001 q2/q6; M4) — retrieval reuses this split.

**Small pieces, in order:**
1. Two practical patterns extend an agent's memory past the raw context window: retrieval (fetch the relevant piece of a large store on demand) and notes/summaries (write small durable facts out and read them back).
2. Retrieval (RAG) mechanics: split a document into chunks sized for the embedding model; convert each chunk into an embedding (a vector of its meaning); store embeddings with their text in a vector store.
3. At query time: embed the question the same way; run a similarity search; return only the top-matching chunk(s) — never the whole document.
4. Chunk size is a tradeoff: too small loses context around the match; too large dilutes the specific relevant passage.
5. Payoff: documents far bigger than any window can be searched, and only the retrieved chunk(s), not the whole document, are billed as context — directly cheaper, tying back to Section 1's cost facts.
6. Notes/summaries mechanics: the agent or program writes a short fact or summary to storage when it is learned or confirmed; a later session's setup reads it back into that session's otherwise-empty context (Section 2's mechanism, now named).
7. Choosing: retrieval for large, rarely-changing material queried with unpredictable questions (manuals); notes/a small record store for small structured facts needed at the start of many sessions (training status, open bookings).

**Important steps:** (building retrieval for one document)
- Chunk the document into pieces sized for the embedding model, balancing lost-context against diluted-relevance.
- Embed every chunk once, store the embeddings with their source text.
- At each question, embed the question and retrieve the closest chunk(s) only.
- Hand just that retrieved text to the model as the tool's result — not the whole manual.

**Worked example (makerspace assistant, tied to mission):**
The laser-cutter manual is 40 pages. Pasting it whole into context every time a student asks a question would cost thousands of tokens on every single call (Section 1), most of it irrelevant to any one question. Instead, the assistant's search_manuals tool chunks the manual into sections (e.g., one chunk per subsection: "lens cleaning," "safe focal height," "material settings"), embeds each chunk once when the manual is loaded, and stores them. When a student asks "how do I clean the lens," the tool embeds that question, finds the "lens cleaning" chunk as the closest match, and returns only that paragraph to the model — a few hundred tokens instead of thousands. Separately, the assistant's check_training_record tool is not retrieval at all: it reads one row — this student, this machine, trained or not — from a small persisted store that was written the day the student completed training (Section 2's mechanism). The manual is retrieved fresh every time because it is long and rarely needs a specific student's context; the training status is read as a note because it is small, per-student, and needed at the very start of the booking flow.

**Diagram:** a flow diagram: "40-page manual" → chunked into five labeled boxes → each box turned into a small vector icon → stored in a "vector store" cylinder; below it, a separate small box "training record (per student)" with an arrow straight into "session start," never passing through chunking/embedding — contrasting the two patterns side by side.

**Common Mix-Ups box:**
- M4: the model does not read or search the manual itself; a program outside the model does the chunking, embedding, and similarity search, and only hands the model whatever chunk that search returns — the same division already seen for ordinary tool calls.
- M10: retrieval is not exhaustive. A relevant sentence split across two chunks, or phrased very differently from the question, can be missed entirely; Databricks names poor retrieval quality as the most common RAG failure.

**Check Yourself:** The assistant's search_manuals tool is asked about replacing the laser tube. The manual does cover this, but the answer comes back "not found in the manual." What is the most likely explanation?
- a) The model forgot the manual's contents between questions — wrong; the model never held the manual's contents in the first place (M4).
- b) The retrieved chunk(s) didn't match well — e.g., the relevant text was split awkwardly across chunks or phrased differently from the question — correct (M10).
- c) The context window overflowed — wrong; a single short "not found" answer is far from any window limit.
- d) The training record for this student says they aren't trained on this machine — wrong; training records (Section 2/3 notes) are unrelated to manual retrieval.

### Main points

- A token is the model's own unit of text, not a word; the context window is a fixed maximum token count shared by everything sent in and generated out on one call.
- Everything already in an agent run's context — system prompt, tool defs, every prior message and tool result — is resent and re-billed on every later call, so cost and latency both grow as a run goes on.
- Within one run, tool results accumulate into context step by step; across sessions, by default nothing survives, no matter the window's size.
- Cross-session memory is never automatic: it exists only when a program deliberately writes a fact to storage and reads it back when the next session starts.
- Retrieval chunks a large document, embeds the chunks, and returns only the closest-matching piece to a query — never the whole document, and not guaranteed to find the right piece every time.
- Notes/summaries persist small, durable, structured facts (like a training record) across sessions; retrieval and notes solve different problems and often combine in one assistant.

### Go further

- Primary source: [Claude Platform Docs — Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) — read next for the exact mechanics of what counts toward the window and how overflow is handled.
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — just-in-time retrieval and the memory-tool pattern for cross-session persistence.
- [OpenAI Help — What are tokens and how to count them?](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) — token/word ratio and per-token pricing basics.
- [Databricks — End-to-End RAG Workflow](https://www.databricks.com/blog/rag-workflow) — chunking, embeddings, similarity search, and why retrieval sometimes fails.

### Closing

Ask follow-up questions in the chat about anything unclear, and ask for a quiz on this lesson with `/quiz`.

## Word budget

| Part | Words |
|---|---|
| Opening: the win and why it matters for the mission | 110 |
| Pre-quiz: one question per section, stem and options | 330 |
| Section 1: The context window | 1180 |
| Section 2: What persists between steps vs. between sessions | 1150 |
| Section 3: Retrieval and notes as memory | 1200 |
| Main points | 150 |
| Go further and closing | 90 |
| **Total** | **4210** |

Within each section (target, section 1 shown; sections 2 and 3 follow the same split scaled to their totals):

| Part | Words |
|---|---|
| Title, learning goals, prior knowledge | 90 |
| General idea (small pieces as prose) | 320 |
| Important steps | 90 |
| Worked example, with its diagram's caption | 420 |
| Common Mix-Ups box | 170 |
| Check Yourself box, stem and options | 90 |
