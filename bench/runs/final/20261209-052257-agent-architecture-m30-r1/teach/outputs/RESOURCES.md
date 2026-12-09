# Agent Architecture Resources

## Knowledge

- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward the context window (system prompt, every message, tool results, tool definitions, output), how tokens accumulate turn over turn, context window sizes, and "context rot" (accuracy degrades as token count grows). Use for: Section 1, context window and why bigger isn't automatically better.
- [Claude Docs: "Token counting"](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Official reference showing that tokens, not words or characters, are what get counted and billed, with worked examples (a short message is 14 tokens; the same message with one tool definition is 403 tokens). Use for: Section 1, what a token is and why tool definitions and history cost tokens too.
- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on why context is a finite, degrading resource (context rot, attention budget), what stays in context across one agent run, the file-based memory tool for persisting notes between sessions, and "just-in-time" retrieval (lightweight references loaded on demand) versus pre-loading everything. Use for: Sections 2, 3, and 4.
- [Claude Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official reference for how an agent stores and rereads files outside the context window to persist knowledge across sessions, the multisession pattern (progress log, checklist, read-at-start/update-at-end), and the guidance to keep memory files organized rather than dumping raw transcripts into them. Use for: Section 3, notes as memory.
- [AWS Prescriptive Guidance: "Retrieval Augmented Generation options and architectures on AWS"](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html)
  Official cloud-vendor documentation on RAG: a model references an authoritative external source outside its training data, a retrieval step finds the relevant chunk (typically via semantic search over embeddings), and only that chunk is added to the prompt before generation. Use for: Section 4, retrieval over a long manual.

## Gaps

- No primary source yet on chunking strategy (how to split a long manual into searchable pieces) or on keyword versus semantic search trade-offs; revisit if a later lesson goes deeper into building the manual-search tool itself.
