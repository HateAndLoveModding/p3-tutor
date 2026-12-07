# Review record: lesson 0001, context and memory in an agent

Reviewed by `lesson-reviewer`, one pass, before writing `lessons/0001-context-and-memory-in-an-agent.html`.

## 1. Technical correctness and facts

- Found: the "roughly four characters per token" claim, attributed to the Anthropic glossary, overstated the source, which gives ~3.5 characters/token for earlier tokenizers and fewer for newer ones. **Fixed**: changed to "three to four characters... varies by model and tokenizer" in both the general idea and the Common Mix-Ups box, and dropped the derived "35,000 to 40,000 words" figure in favor of "well under 50,000 words."
- Found: a quoted phrase in Section 3 ("without cluttering the active context") did not appear verbatim in the cited Anthropic article. **Fixed**: replaced with the article's actual phrase, "build up knowledge bases over time, maintain project state across sessions, and reference previous work without keeping everything in context."
- Everything else checked (context window definition, what counts toward it, "previous turns are preserved completely," context rot, RAG definition, the memory tool's behavior, all four worked examples, all figures, all quiz items, all links) matched the sources. No change needed.

## 2. Pedagogy and clarity

- Found: Section 1 and Section 3 each listed a "decision point" in Important Steps but their worked examples only narrated outcomes without showing the decision being made. **Fixed**: added a sentence to each worked example showing the decision actually happening (S1: why `search_manuals` was built to return one paragraph, not the whole file; S3: the program deciding to save only the fact, not the conversation).
- Everything else (section structure, prior-knowledge links, clarity, Common Mix-Ups format, quiz quality, section ordering) had no findings.

## 3. Alignment with the learning goal

No findings. The four sections map directly onto the three clauses of O3, nothing strays into out-of-scope material (workflows vs. agents, multi-agent), and the level and examples fit `NOTES.md` and `MISSION.md`.

## 4. Overall quality

- Found: the lesson ran long against the word budget, and Section 1's and Section 4's Common Mix-Ups boxes repeated the same point (a big window doesn't make loading a whole manual a good idea) with no new angle. **Fixed**: removed the duplicate Mix-Ups box from Section 4, which also trims the lesson back toward the 30-minute target, consistent with the learner's stated preference for "as short as possible."
- Found: in Figure 2, the fourth call's box was drawn shorter than the other three, with smaller text crammed in, making the most important call in the trace look the least emphasized. **Fixed**: made all four boxes the same height and widened the viewBox to fit.
