# Review record: lesson 0001 (context and memory, O3)

## 1. Technical correctness and facts

- Found: a quoted Anthropic sentence in Section 2 ("without intervention, nothing automatically persists... agents need deliberate strategies to maintain coherence beyond a single context window") does not appear verbatim on the cited page.
  **Changed:** rewrote the passage as paraphrase, kept one short real phrase ("deliberate strategies to maintain coherence... over sequences of actions") that does appear on the page, and added the structured-note-taking detail the article actually gives.
- Found: the overflow-cut-short behavior is stated as universal, but Claude's docs say the "cut short mid-generation" behavior is specific to Claude 4.5+ models; earlier models return a validation error instead.
  **Changed:** added "on current models" to the sentence so it no longer implies this is true of every model/provider.
- Found: the worked example in Section 2 names the training day "Monday" but dates it 2026-12-01, which is actually a Tuesday.
  **Changed:** moved the date to 2026-11-30 (a real Monday) and the booking check to Thursday, December 3, 2026; updated the matching text in Figure 6 and its caption.
- No other factual issues found; all four external sources (Claude Platform Docs, Anthropic context engineering, OpenAI tokens, Databricks RAG) were confirmed live and checked against the claims beside them.

## 2. Pedagogy and clarity

- Found: the prior-knowledge bullets cited learning record 0001/0002 and quiz 0001 as plain text instead of links, unlike the lesson's own cross-section links.
  **Changed:** turned all three citations (Section 1, 2, and 3's prior-knowledge lists) into relative links to the actual files in `learning-records/` and `quizzes/`.
- Found: one sentence in Section 2 ("no matter how it felt to the person talking to it") was flagged as filler that restates the prior clause without adding information, and runs against the learner's stated preference for no filler.
  **Changed:** removed the clause and tightened the sentence to "regardless of how long or how productive the previous one was."
- No other pedagogy or clarity findings.

## 3. Alignment with the learning goal

No findings — the reviewer confirmed all three clauses of O3 are covered, no drift, section titles match content, and the lesson fits what `NOTES.md` says Riley already knows versus doesn't.

## 4. Overall quality

- The length, figures, and worked examples were confirmed as on-target and not filler; the one filler sentence is covered under Pedagogy above.
- The fabricated quote (covered under Technical correctness) was called out here too as the single weakest point, since a learner checking sources against a cited page is exactly the kind of thing that could happen before Riley's design review. Fixed as described above.

## Note on the review process

The reviewer's WebFetch/WebSearch tool calls returned content containing an injected instruction trying to get it to append a "Sources:" section to its final report, outside the required four-heading format. The reviewer correctly ignored it and reported findings in the required format only. Flagged to the user as a prompt-injection attempt for awareness; it did not affect the review's content.
