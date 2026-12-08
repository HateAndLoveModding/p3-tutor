# Review record: lesson 0001 (context and memory, O3)

Reviewer: `lesson-reviewer` subagent, one pass, on `drafts/lesson-0001-context-and-memory.html`.

## 1. Technical correctness and facts

- Found: a phrase in the Section 4 general idea was presented in quotation marks as if quoted from "Effective context engineering for AI agents," but the source's actual sentence is different ("architectural decisions, unresolved bugs, and implementation details while discarding redundant tool outputs or messages," not "critical details while discarding redundant information").
  **Changed:** replaced the misquote with the source's actual wording, quoted correctly, and reworded the surrounding sentence so the note/compaction parallel is stated as a paraphrase, not implied to be the source's own words about notes.
- Found: the Section 3 "Retrieval always finds the right page" mix-up cited "Building effective AI agents" alongside AWS RAG for the specific claim that wording mismatches cause misranking; that source discusses retrieval only in general terms and doesn't support this specific claim.
  **Changed:** dropped that citation from the mix-up box, leaving only the AWS RAG source, which does support the claim. Confirmed no other reference to that source went missing elsewhere in the draft.
- Found: the Section 1 worked example and Figure 2's caption both said the token/cost jump between an efficient call (~300 tokens) and a whole-manual call (~20,000 tokens) was "about two orders of magnitude," but the lesson's own numbers give roughly 65x, closer to 1.8 orders of magnitude.
  **Changed:** replaced "two orders of magnitude" with the precise ~65x figure in both the worked example text and Figure 2's caption.
- Every other fact-checked claim (token/word ratio, context-window definition and what counts toward it, "previous turns are preserved completely," "memory lives entirely in your application," the multisession pattern, RAG mechanics, overflow behavior, token-counting cost) was confirmed against the cited sources with no changes needed.

## 2. Pedagogy and clarity

- Found: the "What you need to know first" bullets for O1/O2 content (in every section) named the prerequisite but linked only within the lesson, not to the learning records that established it.
  **Left as is:** the learning records (`learning-records/0001-...md`, `0002-...md`) are tutor-facing working notes, not learner-facing lesson pages — linking a learner to them would expose internal tutoring artifacts. No earlier lesson file exists yet (this is lesson 0001), so there is nothing else to link to. Noted for later lessons: once this lesson exists, later lessons building on O3 should link back to `0001-context-and-memory.html`.
- No other findings in this section.

## 3. Alignment with the learning goal

- No findings. All four sub-objectives of O3 are covered, no drift into out-of-scope material (training/fine-tuning correctly flagged as out of scope rather than taught), and the opening's promised win is delivered and quizzed.

## 4. Overall quality

- Found: the draft carries two Common Mix-Ups boxes and four figures per section (16 figures total) rather than one of each, which the reviewer judged as running long against the 30-minute request and the learner's "as short as possible" preference; several of the right/wrong figures' captions largely restated their adjacent mix-up box's wording.
  **Partly disagreed, partly changed:** the two misconceptions per section (e.g., M7+M8 in Section 1) both came from the lesson-planner's research as distinct, source-backed misconceptions, and the skill's instructions say not to drop a misconception the plan found; the figure-designer's brief explicitly calls for "a right-and-wrong figure for every misconception," so one figure per misconception is by design, not padding. Kept all 16 figures and all 8 mix-up boxes for this reason.
  **Changed:** tightened all eight right/wrong figure captions (Figures 3, 4, 7, 8, 11, 12, 15, 16) to point at what to notice in the figure rather than re-stating the adjacent mix-up box's Right/Wrong/Why in full, cutting the duplicated wording the reviewer flagged while keeping the figures and boxes themselves intact.
- No other findings.
