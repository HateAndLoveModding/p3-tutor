# Agent Architecture Resources

## Knowledge

- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Authoritative definition of the context window: what counts toward it (system prompt, every message, tool results, tool definitions, the model's own output), how it accumulates turn by turn, "context rot" as context grows, window sizes, and what happens on overflow. Use for: the context-window and tokens/cost section, and for precise, checkable claims about what is "in context" at a given step.
- [Docs: "Token counting" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  How to count tokens before sending a request, why counts are model-specific (tokenizer changes shift counts ~30%), and that counting is free but billing is not. Use for: tying tokens to real pre-flight cost checks.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How an agent persists notes to files outside the context window and reads them back in later sessions; the multisession pattern (progress log, checklist, end-of-session update); explicit statement that memory lives entirely in the surrounding application, not in the model. Use for: the "what's kept across sessions" and "notes as memory" sections.
- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Explains context rot (accuracy falls as token count grows, because attention is a limited budget), contrasts pre-loading everything with "just-in-time" retrieval, describes note-taking as memory stored outside the context window and pulled back in later, and describes compaction/summarization as lossy-by-design distillation. Use for: the conceptual thread that ties all four sections together.
- [Anthropic Research: "Building effective AI agents"](https://www.anthropic.com/research/building-effective-agents)
  Frames retrieval, tools, and memory as augmentations on top of a plain LLM call. Already used for the O2 lesson; reused here for the retrieval framing.
- [Help Center: "What are tokens and how to count them?" (OpenAI)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Plain-language, vendor-general facts: 1 token is roughly 4 characters or about ¾ of an English word (100 tokens ≈ 75 words); tokens, not words, are the billing and capacity unit. Use for: correcting "a token is a word."
- ["What is Retrieval-Augmented Generation (RAG)?" (AWS)](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Step-by-step mechanics: source documents are chunked and embedded into a vector database; a query is embedded the same way and matched by similarity; the matching chunks are inserted into the prompt; and RAG is explicitly contrasted with retraining a model as the cheaper way to add domain-specific documents. Use for: the retrieval section's general idea and worked example.

## Wisdom (Communities)

(none used for this lesson)

## Gaps

- No source here yet compares retrieval quality trade-offs specifically for short manuals (tens of pages) versus the large corpora most RAG write-ups assume; the makerspace's few machine manuals are small enough that simpler keyword or whole-document approaches may compete with embeddings. Worth a future search before the team commits to a vector database.
- Exact context-window sizes and prices move often across vendors; re-check current numbers against vendor docs before quoting a figure to the sponsor or in a budget document, rather than reusing what is cited here.
