# Plan: O3 Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.

30 minutes. Word aim: about 4,200 (range 3,000-4,500).

## Research report

### Section 1 — The context window: what the model sees, and what it costs

- A token is the unit an LLM reads and writes: a chunk of text, not a word or a character. Tokens, not words, are what get counted and billed. Source: [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) — a bare message ("Hello, Claude" plus a one-line system prompt) is 14 tokens; the same message with one small tool definition added is 403 tokens.
- The context window is all the text a model can reference when generating a response, including its own output: a "working memory," not the training data. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- Everything in a request counts toward the window: the system prompt, every message, every tool result, and the tool definitions themselves — not just the user's latest question. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- Context windows are large (200k-1M tokens on current models) but not infinite, and cost and latency scale with tokens used, in and out. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- More context is not automatically better: as token count grows, accuracy and recall degrade — "context rot" — because attention is a finite resource spread over more tokens. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

**Misconceptions**
- M: "Tokens are basically words, so a 50-page manual costs about 50 pages of context." Right: a token is a sub-word chunk (roughly 3/4 of a word on average); a 50-page manual is tens of thousands of tokens, and every tool definition and prior message in the request adds more on top. Why tempting: in casual use people say "word count" and "token count" interchangeably. Case: the token-counting example where adding one short tool definition more than multiplies the token count. Source: [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting).
- M: "A bigger context window is strictly better — just put everything in." Right: accuracy degrades as the window fills (context rot), so what is curated into context matters as much as how much room is available. Why tempting: more information sounds like it can only help. Case: pasting an entire 80-page manual into every request versus pasting just the relevant page. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

### Section 2 — What stays in context during one run, and what's gone when a new session starts

- Each call to the model is a separate, stateless call: nothing is held "in the model's head" between steps. What looks like memory during a run is the program resending the whole transcript so far (system prompt, tool defs, every message and tool result) as input on every single call. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) — "previous turns are preserved completely" and "the input and output of turn 1 become part of the input of turn 2."
- This is why token use (and cost) climbs as an agent takes more steps in one run: step 5's input includes everything from steps 1-4. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- A new session starts with an empty context window. Nothing from a previous session is present unless the program deliberately puts it there. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) ("Assume interruption: your context window might be reset at any moment").
- Long-running agents must plan for this: anything that must survive past the current run has to be written somewhere outside the context window and reloaded later. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).

**Misconceptions**
- M: "The model remembers things as it works, the way a person keeps something in mind." Right: there is no persistent state inside the model between calls; every call is independent, and the full transcript is resent as input each time, which is also why it gets more expensive step by step. Why tempting: from the outside, an agent that refers back to something from three steps ago looks like it "remembered" it. Case: tracing a 3-step booking request and showing that call 3's input literally contains calls 1 and 2 in full. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) diagram of turns accumulating.
- M: "The assistant will remember our conversation from last week automatically." Right: a new session's context window starts empty; without an explicit save-and-reload step, the previous session's transcript is simply gone. Why tempting: chat products often hide this by re-injecting history for you, making it feel automatic. Case: a student who asked about laser cutter training last week gets treated as a stranger this week unless something was saved. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

### Section 3 — Giving the agent memory between sessions: saving and loading notes

- Memory, in this sense, is not the model's weights changing (no retraining); it is external storage — files, a database — that the program writes to and reads back, then feeds into context as text. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("Claude can create, read, update, and delete files that persist between sessions").
- An agent with memory checks its memory store before starting a task, then records what it learns there as it works, so a later session can pick up where the last one left off. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- The multisession pattern: an initializing session sets up a progress log and a scope checklist; every later session reads those files first to restore state without re-deriving everything; each session updates the log before it ends so the next one starts accurate. Source: [Memory tool — multisession pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#multisession-software-development-pattern).
- Good memory files are organized notes, not raw transcripts: writing down only what matters (decisions, status, facts) keeps the store small and useful; dumping entire conversations back in defeats the point of having a limited context window at all. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) (guidance to keep the memory directory "coherent and organized," write down only what's relevant).

**Misconceptions**
- M: "Memory means the model is being retrained on what happened." Right: the model itself is unchanged; memory is a file or record the surrounding program saves and later reads back into context as ordinary text. Why tempting: "the system learned something" sounds like the model learned it internally. Case: a makerspace assistant's training-record note for one student doesn't make the model "know" anything about other students — it's just a file the program chooses to load for that student's session. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- M: "The safest memory is to save the whole conversation, so nothing is lost." Right: saving a short, organized note (what was decided, what's still open) serves a later session better than a raw transcript, which is expensive to re-read and buries the useful facts in noise. Why tempting: saving everything feels safer than choosing what to keep. Case: a progress log line ("Student #142 certified on laser cutter, 2026-12-01") versus pasting back the entire training conversation. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).

### Section 4 — Retrieval: finding the right piece of a long document instead of pasting it all in

- RAG (retrieval-augmented generation): before generating an answer, a retrieval step finds the relevant piece of an external source and adds just that piece to the prompt, rather than relying only on what the model learned in training or on a document pasted in full. Source: [AWS Prescriptive Guidance — RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html).
- The retrieval step is typically semantic search: the long document is broken into chunks ahead of time, and the system matches the user's question against those chunks to find the most relevant one(s), independent of exact wording. Source: [AWS Prescriptive Guidance — RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html).
- This is "just-in-time" context: instead of pre-loading an entire manual up front, the agent keeps a lightweight way to search it (a tool call) and only pulls in the specific section a given question needs, when it needs it. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- Retrieval can happen more than once per run: each new sub-question can trigger its own search, so the agent never needs the whole document in context at once. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).
- Retrieval is carried out the same way any tool is used in the agent loop: the model requests a search, the program runs it against the document store, and the result (just the matching chunk) comes back as a tool result. This connects directly to tool calling already covered (prior lesson/learning record on the agent loop).

**Misconceptions**
- M: "Retrieval means giving the model the whole document so it can search through it." Right: the search happens outside the model, run by the surrounding program (matching the query against pre-split chunks); the model only ever sees the chunk(s) that come back as a tool result, not the full document. Why tempting: "search" sounds like something the model does by reading everything. Case: a question about a 3D printer's nozzle-clog fix pulls in one paragraph of an 80-page manual, not all 80 pages. Source: [AWS Prescriptive Guidance — RAG options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html).
- M: "You only retrieve once, at the start, then you're set for the rest of the conversation." Right: a multi-part question can trigger a new search for each part, since the agent only knows what to look for once it sees how the question unfolds. Why tempting: it mirrors how a person might open one reference book and stick with it. Case: "How do I clear a nozzle jam, and do I need to retrain after?" needs two separate lookups — a troubleshooting section and a certification policy. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

## Lesson plan

**The win:** By the end of this lesson, Riley can decide, for the makerspace assistant, what the model sees on a given call, what has to be written to a file to survive past the current run, and when to fetch a page of a manual instead of pasting the whole thing in — the three decisions behind MISSION.md's "I can decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual."

**Pre-quiz** (one question per section, covers before the first section):
1. (S1) A short, scenario-based question on whether a longer system prompt + tool list costs more tokens even before the user asks anything — correct option names that tool definitions and system prompt count toward the window; distractors: "only the user's message counts," "cost depends on words not tokens," "context window size is about memory in GB."
2. (S2) Scenario: an agent takes 4 tool-calling steps in one run; does the model "recall" step 1 on step 4, or is it resent? Correct: resent as part of the input each time. Distractors: model has internal memory of earlier steps; only a summary is kept automatically; nothing from step 1 reaches step 4.
3. (S3) Scenario: will the assistant know a student's training status from a visit two months ago without anything saved? Correct: no — a new session starts empty unless a note was saved and reloaded. Distractors: yes, the model remembers all past students; yes, as long as it's the same model version; only if the student repeats their name.
4. (S4) Scenario: best way to answer a question from an 80-page manual. Correct: search for the relevant section and add just that to the prompt. Distractors: paste the whole manual every time; rely on the model's training; summarize the whole manual once and never update it.

**Sections** (four; each has the eight parts from `references/LESSONS.md`):

1. **The context window: what the model sees, and what it costs**
   - Learning goals: define token and context window; explain what counts toward a request's tokens; explain context rot and why bigger context isn't automatically better.
   - Prior knowledge: a model turns text in into text out (learning record 0001, no lesson file — state briefly); the agent loop (learning record 0002, no lesson file — state briefly).
   - General idea: token definition; context window definition (working memory, not training data); everything in a request counts (system prompt, messages, tool results, tool defs, output); sizes are large but finite; context rot.
   - Important steps / things to weigh: what counts toward a request (list); why cost and risk both rise with tokens used; the practical question "does this need to be in context right now?"
   - Worked example: estimate the token cost of three ways to answer "what's the max thickness the laser cutter can cut?" — (a) paste the full 80-page manual every request, (b) paste the system prompt + tool list + one relevant paragraph, (c) show rough numbers for each and what breaks the small model budget from MISSION.md.
   - Diagram: a bar/fill diagram of a context window filling up across three options, with a line marking the budget limit.
   - Common Mix-Ups: tokens-vs-words; bigger-is-always-better vs. context rot.
   - Check Yourself: scenario MCQ on which of four requests uses the fewest tokens, tying token count to what's included.

2. **What stays in context during one run, and what's gone when a new session starts**
   - Learning goals: trace what's resent on each model call within one run; state what persists between separate sessions by default (nothing); explain why both cost and "memory" inside one run come from resending the transcript.
   - Prior knowledge: the agent loop (learning record 0002); Section 1's context window.
   - General idea: each model call is stateless; the growing transcript is resent every call; this is the mechanism behind "the model remembers what it just did" within a run; a new session starts with an empty window.
   - Important steps: trace a request across calls — call 1 input, call 1 output (a tool request), call 2 input (everything from call 1 plus the tool result), and so on; contrast with: new session next week, input starts empty again.
   - Worked example: trace "book the laser cutter for Friday at 3pm" across 3 calls within one run (check calendar, check training record, confirm booking), showing each call's input growing; then contrast with the same student messaging again two weeks later with a fresh, empty context window.
   - Diagram: a step-by-step accumulation diagram (turn 1, 2, 3 inputs growing) next to a "new session" box reset to empty.
   - Common Mix-Ups: "the model remembers like a person" vs. stateless calls with a resent transcript; "the assistant remembers last week automatically" vs. new sessions start empty.
   - Check Yourself: scenario MCQ on what a model call's input contains partway through a multi-step run.

3. **Giving the agent memory between sessions: saving and loading notes**
   - Learning goals: explain that memory here means external storage read back into context, not retraining; describe the read-at-start/write-at-end pattern; distinguish a useful memory note from a dumped transcript.
   - Prior knowledge: Section 2 (sessions start empty); the agent loop's tool calling (program runs an action the model requests).
   - General idea: memory = files/DB the program manages, not a change to the model; check memory at the start, write to it as you learn things, update before ending; keep notes short and organized, not raw transcripts.
   - Important steps: at session start, read the relevant memory file(s); during the session, update them as facts change; at session end, write a short, current note for next time.
   - Worked example: design a per-student memory file for the makerspace assistant (`/memories/students/142.json`: machines certified on, dates) — session in October checks the laser cutter off; student returns in December, assistant reads the file first and skips re-asking about training.
   - Diagram: a loop diagram — session N writes a note, note sits in storage, session N+1 reads it back before anything else happens.
   - Common Mix-Ups: "memory means retraining" vs. external file read back as text; "save everything to be safe" vs. short organized notes beat raw transcripts.
   - Check Yourself: scenario MCQ on what the assistant should do differently for a returning vs. a first-time student.

4. **Retrieval: finding the right piece of a long document instead of pasting it all in**
   - Learning goals: define retrieval/RAG in plain terms; explain that search happens outside the model over pre-split chunks; explain "just-in-time" retrieval and that it can run more than once per request.
   - Prior knowledge: Section 1 (a full manual is too many tokens to always include); tool calling from the agent loop (retrieval is just another tool call).
   - General idea: retrieval = search an external source, add only the matching piece to the prompt; typically semantic search over pre-split chunks of the document; just-in-time — fetch only what's needed, possibly more than once in a run.
   - Important steps: split the manual into searchable chunks ahead of time; on a question, search for the matching chunk(s); hand only that chunk to the model as a tool result; repeat the search for each new sub-question.
   - Worked example: "How do I clear a nozzle jam on the 3D printer, and do I need to retrain after?" — two separate lookups (troubleshooting section; certification policy section) out of an 80-page manual, each returning one chunk, never the whole document.
   - Diagram: a manual split into chunks, a query arrow pointing at the matching chunk, with the rest of the manual greyed out / excluded from context.
   - Common Mix-Ups: "retrieval = give the model the whole document" vs. search outside the model, only the chunk returns; "retrieve once and you're done" vs. a new sub-question can trigger a new search.
   - Check Yourself: scenario MCQ on the best way to answer a question from a long manual.

**Main points** (one line each, covering all four sections):
- The context window is all the text a request sends in (system prompt, tool defs, messages, tool results) plus the output; tokens, not words, are what get counted and cost money.
- More tokens in context is not automatically better: accuracy degrades as the window fills (context rot), so curate what goes in.
- Within one agent run, nothing is "remembered" internally — each model call is separate, and the whole transcript so far is resent as input every time, which is why both tokens and cost rise with each step.
- A new session starts with an empty context window; anything that must survive past the current run has to be saved outside it and loaded back in.
- Memory between sessions means external files the program reads and writes, not a change to the model; short, organized notes (read at start, updated at end) work better than raw transcripts.
- Retrieval finds and inserts just the relevant piece of a long document via search outside the model, and can run more than once per request, so the model never needs the whole document in context.

## Word budget

| Part | Words |
|---|---|
| Opening | 120 |
| Pre-quiz (4 questions) | 240 |
| Section 1 | 850 |
| Section 2 | 850 |
| Section 3 | 850 |
| Section 4 | 850 |
| Main points | 160 |
| Go further + closing | 130 |
| **Total** | **~4,050** |

Within each ~850-word section: title/goals/prior knowledge ~90, general idea ~230, important steps ~90, worked example + figure caption ~260, Common Mix-Ups ~120, Check Yourself ~60.
