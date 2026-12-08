# Plan: O3 — Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory

Requested length: 30 minutes. Word aim: about 4,200 words (100-150 words/minute, aiming ~140/minute).

## Research report

### Primary source

**"Context windows" (Claude Platform Docs), <https://platform.claude.com/docs/en/build-with-claude/context-windows>.**
This is the best primary source because it is the vendor's own precise, checkable definition of the exact object the objective names first ("the context window"): what counts toward it (system prompt, every message, tool results, tool definitions, and the model's own output), how it accumulates turn by turn, what "context rot" means, and what happens on overflow. Every other fact in this lesson either restates something this page says precisely or extends it (tokens, cost, retrieval, memory). It is current, official, and written for exactly this audience (someone about to call a model from code).

### Section 1 — The context window and tokens: what they limit and why they cost money

Small pieces and their sources:
1. A token is the unit a model reads and writes in; roughly 4 characters or about ¾ of an English word (100 tokens ≈ 75 words) — [OpenAI, "What are tokens and how to count them?"](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them). Common words are usually one token; longer or rarer words, and punctuation, split into more.
2. The context window is "all the text a language model can reference when generating a response, including the response itself" — a fixed token budget per model, described as the model's "working memory," distinct from its training data — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
3. Everything in a request counts toward that budget: the system prompt, every message (including tool results, images, documents), the tool definitions themselves, and the output the model generates for that turn — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).
4. Cost is billed per token, input and output separately, and scales with how much is sent and generated each call; counting tokens before sending is free, but sending them is not — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting).
5. "More context isn't automatically better": as token count grows, accuracy and recall degrade — "context rot" — so curating what is in context matters as much as how much room there is — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); elaborated in [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) ("as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases," because attention is a limited budget).
6. If input alone exceeds the window, the call fails outright (an error); if input plus the requested output would exceed it, behavior depends on the model, but the call cannot simply "keep going" past the limit — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows).

### Section 2 — What is kept: within a run versus between sessions

Small pieces and their sources:
1. Within one agent run (O2's loop), each model call is separate, but the program resends the accumulating conversation — every earlier message and tool result — as input each time it calls the model again; "previous turns are preserved completely" within the window — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows). This is why a later step can act on an earlier step's tool result: not because the model "remembers" it between calls, but because the program puts it back in front of the model as text.
2. A new session starts with none of that: nothing from a closed conversation carries over unless the program explicitly stored it somewhere and loads it back in — the memory tool's own framing is that, by default, "memory lives entirely in your application," not in the model — [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
3. Even within a single very long run, the window is finite, so production systems either stop (overflow error), compact (server-side summarization of older turns once near the limit), or rely on memory files outside the window — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) (compaction); [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("for long-running agents, consider using both: compaction keeps the active context small... and memory preserves the information that must survive summarization").
4. This connects back to O1: the model only ever knows its training data plus what is in its current input; "remembering" across steps or sessions is always really "something was put back into the input," never a capability the model has on its own.

### Section 3 — Retrieval: finding the right page in a long manual

Small pieces and their sources:
1. The problem retrieval solves: a knowledge base (here, several machine manuals) is far larger than fits usefully in context, and most of it is irrelevant to any one question, so pasting all of it in every call wastes the budget and triggers context rot — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (contrasts pre-loading everything with "just-in-time" loading, which "dynamically load[s] data into context at runtime").
2. How retrieval works, step by step: documents are split into chunks; each chunk is converted to a numerical vector (an embedding) by an embedding model and stored in a vector database; a question is embedded the same way; the system finds the chunks whose vectors are most similar to the question's vector; only those matching chunks are inserted into the prompt sent to the model — [AWS, "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/).
3. Why retrieval instead of retraining the model on the manuals: "the computational and financial costs of retraining... for organization or domain-specific information are high," so inserting the relevant text into context is the cheaper, faster way to keep an assistant current with documents that change — [AWS RAG](https://aws.amazon.com/what-is/retrieval-augmented-generation/). (Training/fine-tuning itself is out of scope per `MISSION.md`; the point here is only that retrieval is the in-scope alternative.)
4. Retrieval finds the chunk(s) most *similar* to the question by the chosen method, which is a best effort, not a guarantee: a question worded differently from the manual's own wording (synonyms, different terminology) can retrieve the wrong or an incomplete passage — implicit in how similarity search works in [AWS RAG](https://aws.amazon.com/what-is/retrieval-augmented-generation/) and [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents) (models "generat[e] their own search queries," which can also miss).

### Section 4 — Notes and summaries as memory across sessions

Small pieces and their sources:
1. "Memory" across sessions is not a model feature; it is a design pattern: the program writes a few important facts to storage outside the context window (a file, a database row) and reads the relevant part back into context the next time it is needed — [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window").
2. The multisession pattern: a first session sets up memory files deliberately (for example, a progress log and a checklist of what is done); each later session opens by reading those files to restore state, and ends by updating them, so the next session has an accurate starting point — [Memory tool, "Multisession software development pattern"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
3. A note or summary is a compression, and compression is lossy by design: it keeps "critical details while discarding redundant information" so the next session can continue, but anything not written down is gone — [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (describing compaction, the same trade-off that applies to any hand-written note).
4. Because notes are written by a program (or by the model, through a tool the program runs), what gets saved is a design choice: write too little and the next session is missing what it needs; write too much and it defeats the purpose of keeping context small — [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("keep its content up-to-date, coherent and organized... do not create new files unless necessary").

### Misconceptions found

**Section 1**

- **M7 — "A token is a word."** Right: a token is roughly ¾ of an English word, about 4 characters; common words are one token, longer or rarer ones split into several, and punctuation and spaces also cost tokens. Wrong: treating the word count of a manual as its token count. Why: subword tokenizers split unusual or technical words (like "makerspace" or a model number) into multiple pieces, so technical text often has more tokens per word than plain prose. Case: a 1,200-word safety procedure is not 1,200 tokens; it is closer to 1,600, which changes a cost estimate by a third. Source: [OpenAI tokens article](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them).
- **M8 — "A bigger context window is free, and more context in it is always better."** Right: tokens are billed whether or not they were necessary, and beyond some point extra tokens *reduce* accuracy (context rot). Wrong: assuming a 1M-token window means you should use as much of it as possible "just in case." Why: cost scales with tokens sent and generated regardless of window size, and the model's ability to recall and weigh information degrades as token count grows. Case: pasting all five machine manuals into every question, instead of only the relevant page, raises the bill on every call and can make the model miss the one paragraph that answers the question. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows); [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

**Section 2**

- **M3 (reused from O1/O2 quiz) — "The assistant automatically remembers every earlier conversation it has had with a user."** Right: a new session starts with a blank context; anything from before is present only if the program explicitly saved it and loaded it back in. Wrong: assuming the system itself carries memory of past visits the way a person would. Why: the model has no storage of its own between separate calls; its only knowledge is training data plus whatever text is in its current input (O1), and starting a new session means that input no longer contains anything from before unless the program put it there. Case: a student who finished laser-cutter training last week gets asked for their training status again, unless the program checked a saved record. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) ("memory lives entirely in your application").
- **M9 — "Since every agent step is a separate model call (O2), the model forgets what happened in earlier steps of the same run."** Right: within one run, the program resends the whole accumulated conversation — including every earlier tool result — as input to each new call, so later steps do see earlier ones, but only because they are literally re-included as text, not because the model carries anything between calls. Wrong: concluding from "every step is a separate call" that steps are blind to each other. Why: O2 establishes that calls are separate, but does not say what each call's input contains; the input grows with the run. Case: the model's third call in a booking run (the final answer) can reference the calendar result from its first call, because that result is still sitting in the conversation it is given, not because it "recalls" it. Source: [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) ("previous turns are preserved completely").

**Section 3**

- **M10 — "If the assistant can use retrieval, it has read and remembers the whole manual."** Right: retrieval fetches only the few chunks that best match the current question and inserts just those into context for that one call; the rest of the manual is never seen by the model that call. Wrong: thinking retrieval behaves like the model having studied the document ahead of time. Why: retrieval is a per-question search over stored chunks, run fresh each time; nothing about the manual is "in" the model between questions. Case: asking two different questions about the same manual causes two different (and possibly non-overlapping) chunks to be retrieved. Source: [AWS RAG](https://aws.amazon.com/what-is/retrieval-augmented-generation/).
- **M11 — "Retrieval always finds the right page."** Right: retrieval returns the chunk(s) most *similar* to the question under the chosen search method; this is a best effort, and a mismatch in wording between the question and the manual's own terms can retrieve the wrong or an incomplete passage. Wrong: treating a retrieved chunk as guaranteed correct just because retrieval ran. Why: similarity search ranks by vector closeness, not by verified correctness; a question phrased differently from the manual's heading can rank the wrong section higher. Case: "how do I calibrate the bed" versus the manual's heading "build-plate leveling procedure" are close in meaning but not identical in wording, so a weak search can misrank them. Source: [AWS RAG](https://aws.amazon.com/what-is/retrieval-augmented-generation/); [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents).

**Section 4**

- **M12 — "The model can save its own memory without any help; nothing extra needs to be built."** Right: nothing survives past the end of a session unless the surrounding program writes it to storage (a file, a database row) and explicitly loads it back into context later; even when a model "uses a memory tool," the program is the one running every file operation and owning the storage. Wrong: expecting persistence to happen on its own, as a model capability. Why: this is the same floor as M3/O1 — the model only ever has training data plus its current input, and a stored note is simply more text the program decides to put into that input next time. Case: a team that skips building any storage for training records will find the assistant has no way to know, next week, who is already trained, no matter how capable the model is. Source: [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- **M13 — "A summary or note is just as good as keeping the full transcript."** Right: a summary is a deliberate compression that keeps what someone decided mattered and drops the rest; it is lossy by design, which is the point (it keeps context small) but also the risk (it loses what was not written down). Wrong: assuming a note can always be expanded back to the full detail later. Why: compaction and hand-written notes both work by discarding "redundant" information, and what counts as redundant is a judgment call made before the detail is gone. Case: a note that says only "completed laser cutter training" loses the date and who verified it; if the policy later needs a renewal date, that information was never saved. Source: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents).

## Lesson plan

### The win

By the end of this lesson, Riley can look at any point in the makerspace assistant's design and say, correctly: what is in the model's context right now, what will still be there next step, what will be gone the moment the session ends, and which of retrieval or a saved note is the right tool to make the assistant seem to "know" something it cannot otherwise see — directly matching the mission's success criterion about deciding what the assistant keeps, saves, and finds.

### Pre-quiz

1. **(Section 1 — the context window and tokens)** Stem: "Your assistant's context window is the budget of text one model call can read and write. Which statement about it is correct?"
   - a. "A token is one English word, so counting words tells you the token cost." — *Wrong (M7): tokens are subword units, not words; word count underestimates or overestimates depending on the text.*
   - b. "Everything sent to the model in a call — the system prompt, tool descriptions, the conversation so far, and the model's own output — is measured in tokens and counts toward the window and the bill." — *Correct: this is exactly what the context-window doc specifies counts toward the budget.*
   - c. "Context windows are now so large on modern models that size and cost no longer need to be budgeted for." — *Wrong (M8): cost is billed per token regardless of window size, and excess context can even hurt accuracy.*
   - d. "The context window only limits how long the model's reply can be, not what it can read." — *Wrong: the window covers input and output together, not output alone.*

2. **(Section 2 — kept within a run vs. across sessions)** Stem: "A student finishes a chat with your assistant, closes the tab, and returns two days later with a new question. What does the assistant see at the start of the new session, by default?"
   - a. "Everything from two days ago, because agents automatically remember every past conversation." — *Wrong (M3): nothing persists unless the program explicitly saved and reloaded it.*
   - b. "A blank context, unless the program explicitly saved something from before and loads it back in now." — *Correct.*
   - c. "Only the student's previous question, but none of the tool results from that visit." — *Wrong: by default it's nothing at all, not a partial slice.*
   - d. "Nothing from the old session, and also nothing within the new session's own later steps unless each tool result is specially re-requested." — *Wrong (M9): within one run the program resends the whole growing conversation automatically.*

3. **(Section 3 — retrieval)** Stem: "The makerspace has five machine manuals totaling 300 pages. A student asks how to clear a jam on the vinyl cutter. What should a well-designed assistant do?"
   - a. "Paste all 300 pages into context on every question, so the model always has everything." — *Wrong (M8/M10): wastes the budget and risks context rot; most of it is irrelevant to this question.*
   - b. "Search the manuals for the passage(s) that match the question, and insert only those into context for this call." — *Correct.*
   - c. "Rely on the model having memorized the manuals during training." — *Wrong: training is out of scope here and is not how this assistant gets manual-specific knowledge; retrieval, not memorization, supplies it.*
   - d. "Skip the manual and answer from general knowledge of similar machines, since 300 pages is too long to use." — *Wrong: it ignores that retrieval exists precisely to make long documents usable.*

4. **(Section 4 — notes and summaries as memory)** Stem: "The team wants the assistant to remember which safety trainings each student has finished, across visits weeks apart. What should the program do?"
   - a. "Keep the full chat transcript of every past visit, and feed all of it into every new session." — *Wrong: unnecessarily costly and still doesn't solve "weeks apart" sessions that may start with a blank context.*
   - b. "Nothing extra — the model will recall each student automatically once it has talked to them before." — *Wrong (M3/M12): no such automatic recall exists.*
   - c. "Have the program write a short record of confirmed trainings to storage outside the context window, and load the relevant part back in at the start of each new session." — *Correct.*
   - d. "Re-train the model on each student's history before every session." — *Wrong: confuses training with memory, and is far too slow/costly for this use.*

### Section 1 — The context window and tokens: what they limit and why they cost money

- **Learning goals:**
  - Define a token and estimate roughly how many tokens a piece of text costs.
  - Tell what counts toward the context window from what does not.
  - Explain why a bigger context window does not mean "paste in everything."
- **Prior knowledge:** a model turns input text into output text, one token at a time (O1 — tokens mentioned only in passing there, defined properly here); the agent loop sends input to the model and gets output back (O2).
- **Small pieces, in order:** 1–6 from the research report above (token definition and ratio; context window definition; what counts toward it; token-based cost; context rot; overflow behavior).
- **Important steps:** none as a procedure; this section is a mental model, not a sequence.
- **Worked example:** The makerspace assistant gets "Is the laser cutter free Friday afternoon, and what training do I need?" Trace one model call: the input includes the system prompt, the descriptions of `check_calendar` and `search_manuals`, and the student's question — a few hundred tokens total. Contrast this with naively pasting the entire 40-page laser-cutter manual (roughly 15,000 words, about 20,000 tokens by the ¾-word-per-token rule) into that same call: the budget and the bill jump by two orders of magnitude for a question that only needs one paragraph, and the manual's irrelevant 39 pages compete for the model's attention against the one paragraph that matters.
- **Diagram:** a bar showing one call's token budget filled by system prompt + tool descriptions + question (small slice) versus the same budget mostly filled by a whole pasted manual (large slice), with a "cost" axis alongside.
- **Common Mix-Ups:** M7 (token ≠ word) and M8 (bigger/fuller context is not automatically better or free), as detailed above.
- **Check Yourself:** Stem: "Your model's context window is 200,000 tokens. The system prompt, tool descriptions and conversation so far already total 190,000 tokens, and the manual passage you want to add is 15,000 tokens. What happens if you add it to this call?"
  - a. "It's added to the running total (190k + 15k = 205k), which is over the 200k limit, so the call either fails or the model can't use all of the added text." — correct.
  - b. "It's fine, because only the final answer counts toward the context window, not what you send in." — wrong, inputs count too.
  - c. "It's fine, because tool descriptions don't count toward the window, only user messages do." — wrong, tool definitions count.
  - d. "It's fine, because near the limit the model automatically drops the oldest 15,000 tokens of the system prompt to make room." — wrong, no such automatic trimming of the system prompt happens by default.

### Section 2 — What is kept: within a run versus between sessions

- **Learning goals:**
  - Explain why a later step in one agent run can act on an earlier step's tool result.
  - State what, by default, survives when a session ends and a new one begins.
  - Identify the one thing that changes that default (something the program explicitly saves and reloads).
- **Prior knowledge:** every agent step is a separate model call, and results are carried back to the model by the program (O2); what counts toward a model call's input (Section 1 of this lesson).
- **Small pieces, in order:** 1–4 from the research report above.
- **Important steps:**
  - To see what a given step "knows," read what the program actually sends as that call's input, not what happened earlier in the run.
  - To see what a new session "knows," check only what the program explicitly loads back in at the start; assume blank context otherwise.
- **Worked example:** Trace the laser-cutter booking run from O2's lesson across three calls: call 1 → model requests `check_calendar`; call 2's input includes the question *and* `check_calendar`'s result, and the model requests `check_training_record`; call 3's input includes the question and *both* tool results, and the model writes the final answer. Nothing was "remembered" — each input simply grew. Now fast-forward: the same student returns next week in a brand-new session. Unless the program separately saved "this student completed laser-cutter training on this date" to a database and loads that record into the new session's input, the assistant starts from nothing and must ask or re-check from scratch.
- **Diagram:** three stacked boxes (call 1, 2, 3) each showing the input growing by one more tool result, next to a fourth box labeled "new session" that resets to empty unless an arrow from external storage feeds something back in.
- **Common Mix-Ups:** M3 (no automatic memory across sessions) and M9 (steps within a run are not blind to each other; the program resends history), as detailed above.
- **Check Yourself:** Stem: "In one agent run, the model calls `check_calendar`, gets a result, then calls `check_training_record`, then writes the final answer. When the model is called the third time to write that final answer, what does it see about the `check_calendar` result?"
  - a. "Nothing; only the newest tool result is sent each time." — wrong.
  - b. "It sees the `check_calendar` result too, because the program includes the whole growing conversation — the question and every earlier tool result — as input each time it calls the model again." — correct.
  - c. "It remembers the result the way a person remembers a fact, carried inside the model between calls." — wrong, contradicts O1: the model has no memory of its own between separate calls.
  - d. "It would see it only if the student repeats the calendar information in their next message." — wrong, the program resends it regardless.

### Section 3 — Retrieval: finding the right page in a long manual

- **Learning goals:**
  - Explain, in order, how a question gets matched to the right passage of a long document.
  - State why retrieval is the cheaper alternative to retraining a model on new documents.
  - Recognize that retrieval is a best-effort search, not a guarantee.
- **Prior knowledge:** the context window is a limited, costly budget (Section 1); what's kept across sessions is only what's explicitly loaded in (Section 2) — retrieval is one way to load in exactly the right thing, on demand.
- **Small pieces, in order:** 1–4 from the research report above.
- **Important steps:**
  1. Split each manual into chunks (sections or paragraphs).
  2. Convert each chunk into an embedding (a numerical vector) with an embedding model, once, ahead of time.
  3. When a question comes in, embed the question the same way.
  4. Find the chunk(s) whose embeddings are most similar to the question's embedding.
  5. Insert only those matching chunks into the model's context for this call.
- **Worked example:** A student asks, "How do I load thicker filament in the Ultimaker?" The makerspace's five manuals are pre-chunked and pre-embedded once when they're uploaded. The question is embedded and compared against all chunks; the "Loading filament" section of the Ultimaker manual — a few hundred words — comes back as the closest match and is the only manual text added to this call's context, instead of the full 60-page manual. If a student instead asks "how do I calibrate the bed," which doesn't share wording with the manual's heading ("build-plate leveling procedure"), the search may rank a less relevant chunk higher — a concrete case of retrieval's limits, worth testing before the design review.
- **Diagram:** a flow: [manuals → chunks → embeddings → vector store] on one side; [question → embedding → similarity search → top chunk(s) → inserted into prompt] on the other, meeting at the vector store.
- **Common Mix-Ups:** M10 (retrieval ≠ the model having read the whole manual) and M11 (retrieval is a best-effort similarity match, not a guarantee), as detailed above.
- **Check Yourself:** Stem: "A student asks 'How do I calibrate the bed on the Prusa printer?' using exactly those words, but the manual's heading reads 'Build-plate leveling procedure.' What is the practical risk retrieval has to manage here?"
  - a. "The similarity search might rank a different, less relevant passage above the true match, because it searches by vector closeness, not by guaranteed correctness." — correct.
  - b. "None; the model already memorized the manual during training." — wrong, conflates retrieval with training.
  - c. "None; retrieval always returns the one page with the exact matching words." — wrong, overstates retrieval's reliability.
  - d. "The whole manual has to be re-embedded every time any student asks a question." — wrong; chunks are embedded once, not per question.

### Section 4 — Notes and summaries as memory across sessions

- **Learning goals:**
  - Explain what actually has to be built for an assistant to "remember" something across sessions weeks apart.
  - Describe the write-now, read-later pattern for session-spanning notes.
  - Weigh what a note gains (small, cheap context) against what it risks losing (detail not written down).
- **Prior knowledge:** nothing survives a session boundary by default (Section 2); context is a costly, limited budget worth curating (Section 1).
- **Small pieces, in order:** 1–4 from the research report above.
- **Important steps:**
  1. Decide what's worth keeping past this session (not everything — just what the next session will need).
  2. Have the program write it to storage outside the context window (a file, a database row) at the point it becomes true or at the end of the session.
  3. At the start of the next session, have the program read the relevant note back in, as part of that session's input.
  4. Keep notes short and current; update or delete stale ones rather than piling up new ones.
- **Worked example:** A student must complete three trainings before booking the laser cutter, across several separate visits over a few weeks. The program keeps one short record per student (for example, a few lines: which trainings are confirmed and the date). At the start of each new session, before anything else, the program loads that student's record into context, so the assistant can answer "you still need fire-safety training" without re-asking. At the end of a session where a new training is confirmed, the program updates the record. The note deliberately drops the conversational detail of *how* the training went — only the confirmed fact and date are kept — which is the trade-off: cheap to reload, but anything not written down (like who supervised it) is gone if it's ever needed later.
- **Diagram:** a loop: [session 1 ends → program writes note] → [note sits in storage, outside context] → [session 2 starts → program reads note into context] → [session 2 ends → program updates note] → repeats.
- **Common Mix-Ups:** M12 (persistence requires the program to build it; the model can't save its own memory) and M13 (a note is a lossy compression, not a full substitute for the transcript), as detailed above.
- **Check Yourself:** Stem: "Which setup actually gives the makerspace assistant memory of a student's completed trainings across visits weeks apart?"
  - a. "The chat app keeps the browser tab open the whole time between visits." — wrong, irrelevant to what the model is given as input.
  - b. "The model's weights are updated slightly after each conversation." — wrong, confuses fine-tuning (out of scope) with memory, and isn't what's being built here.
  - c. "The program writes a short record of confirmed trainings to a file or database outside the context window, and reads the relevant part back into context when a new session starts." — correct.
  - d. "Context windows are now large enough that last month's whole conversation can just be resent every time, so nothing needs to be saved separately." — wrong, costly and still doesn't solve sessions that start without that history loaded.

### Main points

- The context window is the token budget for everything one model call reads and writes; tokens, not words, set both the limit and the bill, and filling it fuller is not automatically better (context rot).
- Within one agent run, each model call is separate, but the program resends the growing conversation, so later steps see earlier tool results; across sessions, by default nothing survives unless the program explicitly saves and reloads it.
- Retrieval finds and inserts just the passages that match a question, out of documents too large to fit in context, by comparing embeddings — not by the model having "read" everything, and not with a correctness guarantee.
- Notes and summaries are how a program gives an agent memory across sessions: write the few facts worth keeping to storage outside the context window, and reload them later, accepting that anything left unwritten is lost.

## Word budget

| Part | Words |
|---|---|
| Opening: the win and the mission tie | 130 |
| Pre-quiz: 4 questions, stem + options | 280 |
| Section 1 | 870 |
| Section 2 | 870 |
| Section 3 | 870 |
| Section 4 | 870 |
| Main points | 160 |
| Go further and closing | 150 |
| **Total** | **4,200** |

Each section's 870 words:

| Part | Words |
|---|---|
| Title, learning goals, prior knowledge | 90 |
| General idea | 230 |
| Important steps | 100 |
| Worked example, with its diagram's caption | 260 |
| Common Mix-Ups box | 120 |
| Check Yourself box, stem and options | 70 |
