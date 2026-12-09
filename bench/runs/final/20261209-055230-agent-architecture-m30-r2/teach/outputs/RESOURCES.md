# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Primary source on context rot, compaction, structured note-taking as memory, and just-in-time retrieval vs. pre-loading. Use for: how to decide what stays in context, what gets summarized, and when to fetch something on demand instead of loading it up front.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward a request's token budget, how context accumulates across turns within a session, fixed window sizes per model, and server-side compaction. Use for: anything about tokens, cost, or what a single request actually contains.
- [Claude Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official reference for persistent memory as file read/write tool calls, including the multisession pattern (progress log, checklist, end-of-session update). Use for: designing what an assistant should save between sessions and how it reads it back.
- [AWS: "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Clear, vendor-neutral walkthrough of chunking, embedding, similarity search, and prompt augmentation. Use for: the mechanics of pulling one relevant piece out of a long manual instead of loading the whole thing.
- [aicostlabs.com: "How to Count Claude Tokens"](https://aicostlabs.com/blog/how-to-count-claude-tokens)
  Practical rule-of-thumb figures for tokens-per-word across tokenizer versions. Use for: giving a concrete sense of what a token is before talking about budgets.

## Gaps

- No source yet on vector database choice or embedding model selection for a small-budget student project; will matter if a later lesson goes deeper into building retrieval for the makerspace manuals rather than just explaining the concept.
