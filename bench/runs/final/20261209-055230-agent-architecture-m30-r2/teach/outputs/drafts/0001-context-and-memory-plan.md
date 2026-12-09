# Plan: O3 Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.

30 minutes. Word aim: ~4,200 (range 3,000-4,500).

## Research report

### Section 1 — the context window and its token budget

- A token is the unit the model reads and writes in, not words or characters; roughly 0.75 words per token on older tokenizers (about 1.33 tokens/word), a bit more tokens per word on the newest Claude tokenizer (~1.8 tokens/word on Claude 4.7+). Source: [Claude token counting guide](https://aicostlabs.com/blog/how-to-count-claude-tokens) and [Claude API token counting docs](https://platform.claude.com/docs/en/build-with-claude/token-counting). Use the simple "roughly 3/4 of a word per token" framing and note it's an approximation.
- The context window is "all the text a language model can reference when generating a response, including the response itself" — a "working memory," distinct from training data. Source: [Claude Platform Docs, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- Everything in a request counts toward the window: system prompt, every message (including tool results, images, documents), tool definitions, and the output generated (including thinking). Source: same page.
- Context window capacity is fixed per model: up to 1M tokens on newest models, 200K tokens on others. Source: same page.
- "Progressive token accumulation": each turn's input and output become part of the next turn's input; previous turns are preserved completely — the window does not reset between turns within a session. Source: same page.
- Tokens are priced (input/output tokens billed), so resending accumulated history on every call costs more as a conversation grows. Source: same page (pricing/context window sizing), general Claude pricing model.
- Context rot: as token count grows, accuracy and recall degrade, because of a finite "attention budget" — more context is not automatically better; curating what's in context matters as much as how much room exists. Source: [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents); corroborated on [Claude Platform Docs, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).

Misconceptions:
- "A bigger context window means size stops mattering." Wrong: tokens are still billed per call and extra irrelevant tokens can hurt accuracy via context rot, regardless of the ceiling. Case: pasting a full 40-page manual into every request costs the same whether the window is 200K or 1M — the student's question still only needed one paragraph.
- Confusing "within one run" accumulation with "forgetting between calls" (sets up Section 2's distinction) — addressed primarily in Section 2, flagged briefly here.

### Section 2 — what persists during one run vs. between sessions

- Within a session, previous turns are preserved completely; each step's request and result append to the conversation and carry forward. Source: [Claude Platform Docs, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) ("progressive token accumulation").
- Left unmanaged, this means a long-running agent's context keeps growing step after step until it approaches the model's token limit. Source: same page, "Manage context with compaction" section.
- Compaction: when a long-running conversation nears the limit, the server (or program) summarizes earlier parts of the conversation, distilling critical details ("architectural decisions, unresolved bugs, and implementation details") while discarding redundant tool outputs, then continues from the compressed summary. Source: [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents); [Claude Platform Docs, Context windows — Manage context with compaction](https://platform.claude.com/docs/en/build-with-claude/context-windows).
- Context editing is a related, more surgical tool: clearing old tool results or old thinking blocks instead of summarizing everything. Source: same page.
- None of this is memory between sessions — it is all still inside the one run. Once the process or session ends, the transcript is gone unless something wrote part of it to storage outside the context window first. Source: [Memory tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("Assume interruption: your context window might be reset at any moment, so you risk losing any progress that is not recorded in your memory directory").

Misconceptions:
- "If the model forgot something from earlier in a long chat, it must have silently dropped out of context." Wrong (usually): unmanaged, nothing is dropped automatically — everything accumulates. Apparent "forgetting" late in a long run is usually context rot (too much competing information drowning out one fact) or the app's own deliberate compaction/clearing choosing to drop it — not the model arbitrarily losing data. Case: a 60-turn session where the assistant seems to forget an early answer; the answer is still technically in the transcript, just buried under 59 other turns competing for attention.
- "Because the assistant remembered my preference mid-conversation, it will remember it next time I open a new session." Wrong: in-run carry-over and cross-session memory are different mechanisms. Nothing crosses to a new session unless the program deliberately saved it outside the context window. Case: student states a preference at the kiosk; comes back next week to a brand-new session with no memory of the preference, because nothing wrote it down.

### Section 3 — notes as persistent memory between sessions

- The memory tool "lets Claude store and retrieve information across conversations in a directory of memory files. Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window." Source: [Memory tool — Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- Mechanically, writing/reading memory is just another tool call in the same agent loop already taught (model requests an operation such as `view` or `create`, the program executes it against real storage, the result comes back as a tool result). Source: same page, "How it works" / example walkthrough.
- "Claude automatically checks its memory directory before starting a task" and "reads [files] back in later conversations to continue earlier work" — the read-back at the start of a new session is what makes it feel like the system "remembers." Source: same page.
- Memory supports "just-in-time context retrieval": rather than loading everything up front, the agent records what it learns and reads it back on demand, keeping active context focused. Source: same page (also links to the Effective context engineering piece).
- What belongs in memory: durable facts that matter later — decisions, completed steps, status, standing preferences — not the raw transcript. Dumping the whole conversation into memory reproduces the context-rot/cost problem the next time it's read back in. Source: [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) ("structured note-taking... maintaining precise tallies and strategic notes without keeping everything in active context").
- Security/practical note worth a brief mention: because memory is read back into context verbatim, keeping it current, concise and organized matters, and sensitive data shouldn't be written into it. Source: [Memory tool docs — Security considerations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).

Misconceptions:
- "Writing something to memory means the model itself now remembers it." Wrong: the model has no persistent memory of its own; "remembering" is the surrounding program reading the saved file back into context at the start of the next session. If nothing reads the file back in, the saved note has no effect on the model. Case: a note is written to a file but the next session's code never calls `view` on it — the model behaves as if it never happened.
- "The more detail saved to memory, the safer and better." Wrong: memory content is still read back into context and is still subject to the same token cost and context rot as anything else; it should hold curated, durable facts, not a growing log of everything that was ever said. Case: saving the full transcript of every visit means next session's read-back is dominated by small talk, burying the one fact (training status) that mattered.

### Section 4 — retrieval as memory for a large, existing source

- RAG pairs a model with an external retrieval system so the model's output can reference an authoritative source outside its training data, without retraining. Source: [AWS, What is Retrieval-Augmented Generation?](https://aws.amazon.com/what-is/retrieval-augmented-generation/).
- Mechanics: documents are chunked, each chunk is embedded into a vector representation and stored in a vector database ahead of time; at question time, the query is embedded and matched against stored chunks by similarity, and the most relevant chunk(s) are pulled back. Source: same page.
- The retrieved chunks are then added into the model's input alongside the user's question ("prompt augmentation") — the model answers from real excerpts instead of only from training-time patterns. Source: same page. This directly addresses the "confidently states an outdated fact" problem from learning record 0001, for whatever lives in the retrieved source.
- Retrieval strategies: just-in-time retrieval loads data dynamically during the run using lightweight identifiers (a search query, a file path), fetching only what's needed, when needed; pre-loading retrieves everything relevant up front. Trade-off: just-in-time avoids filling context with irrelevant material (keeps the attention budget free, mirrors how a person looks something up only when needed) but costs an extra step; pre-loading is faster per question but risks pulling in material most questions never need, which still costs tokens and can dilute accuracy. Source: [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).
- Retrieval vs. memory: retrieval reaches into a large, mostly static, pre-existing corpus (manuals, policies) that was not generated by the agent; memory (Section 3) is content the agent itself chooses to write and curate about what happened during its own work. They solve the same core problem — not keeping everything in context all the time — for different kinds of information. Implicit synthesis across sources above; stated directly to disambiguate the two for the learner.

Misconceptions:
- "Retrieval and memory are the same thing because both bring in outside information." Wrong: retrieval fetches from an existing large corpus fresh, per question, and nothing is "kept" afterward unless separately saved; memory is specifically what the agent itself wrote down earlier about what happened, read back deliberately. Case: a retrieved manual paragraph about lens replacement isn't "remembered" by the assistant afterward — ask again in a new session, and it is retrieved again, from scratch, not recalled from a memory file.
- "Just preload the whole manual every session so retrieval never slows a question down mid-conversation." Wrong: preloading trades one fast lookup for carrying a lot of likely-irrelevant tokens through the rest of the session — paid on every subsequent call and able to dilute accuracy (context rot) even on unrelated questions; just-in-time retrieval pays a small per-question cost instead of one large session-wide one. Case: a student who only ever asks about the laser cutter still pays, every single turn, for the CNC router and 3D printer sections if the whole combined manual set was preloaded.

## Lesson plan

**The win:** By the end, the learner can decide, for a real request to the makerspace assistant, what the model sees right now (context), what survives to the next tool call in the same run, what should be saved so it survives to the student's next visit (memory), and how to pull in one page of a long manual instead of the whole thing (retrieval) — directly the third bullet of `MISSION.md`'s success criteria.

**Pre-quiz** (one MCQ per section, 4 total):
1. (S1) Why does a request that resends a long chat history cost more and sometimes answer worse than a short one, even within the same model's limit?
2. (S2) An agent has just finished its 30th tool call in one continuous run. What happened to the result of its 2nd tool call?
3. (S3) A student's training record needs to be available to the assistant next month, in a brand-new session. Where must that fact live right now, for that to work?
4. (S4) The assistant needs one paragraph out of a 40-page manual to answer a question. What should happen instead of pasting the whole manual into the prompt?

**Sections** (in order, each building on the last):

1. **Tell what counts toward an agent's context window, and why bigger isn't free.** Pieces: token definition → context window definition and what's inside it → fixed size per model → accumulation within a session → per-token cost → context rot. Worked example: pasting the full laser-cutter manual into every question in a session, cost and accuracy both suffer as the chat goes on. Diagram: a filling token-budget bar across turns, with system prompt / tool defs / history / new question as stacked segments. 2 mix-ups.
2. **Trace what carries forward within one run, and what's lost once the run ends.** Pieces: turns preserved completely within a run → unmanaged growth → compaction and context editing as in-run fixes → ends-of-session wipe unless written out. Worked example: a 60-turn kiosk conversation, compaction of early turns, then the session ends and nothing survives unless saved. Diagram: timeline of one run (context growing) butting up against a hard break into a fresh, empty run. 2 mix-ups.
3. **Decide what the assistant should write to memory between sessions, and how it gets read back.** Pieces: memory = storage outside the context window → it's a tool call, same loop as any other tool → why: avoid re-deriving facts → what to write (durable facts) vs. not (raw transcript) → read-back at next session's start. Worked example: Jordan Lee's training-status memory file, read back three weeks later to block an unqualified booking. Diagram: two sessions, a memory file passing between them, each session's context box separate. 2 mix-ups.
4. **Explain how retrieval pulls one relevant piece from a large manual instead of loading all of it.** Pieces: why whole-manual-every-time doesn't scale → chunk + embed + similarity search → retrieved chunk added to the prompt → just-in-time vs. pre-loading trade-off → retrieval vs. memory distinction. Worked example: `search_manual` tool returning the one "Material Limits" paragraph for a thickness question. Diagram: query → chunked manual store → one matching chunk pulled into context. 2 mix-ups.

**Main points:** one line per section's core claim, plus the retrieval-vs-memory distinction and the "curate, don't accumulate" theme tying all four together.

**Go further:** primary source — [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (ties all four sections together, written by the people who build this). Secondary: [Claude Platform Docs, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Memory tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool); [AWS, What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/).

## Word budget

| Part | Words |
|---|---|
| Opening | 120 |
| Pre-quiz (4 questions) | 260 |
| Section 1 | 870 |
| Section 2 | 850 |
| Section 3 | 870 |
| Section 4 | 870 |
| Main points | 160 |
| Go further + closing | 130 |
| **Total** | **~4,130** |

Within each ~860-word section: title/goals/prior knowledge 90, general idea 220, important steps 90, worked example + caption 250, two Common Mix-Ups 150, Check Yourself 60.
