# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Official engineering writeup on why context is a limited, decaying resource ("context rot"), and the patterns that manage it: just-in-time retrieval, structured note-taking, and compaction. Use for: context window, retrieval, and notes-as-memory (objective O3).
- [Claude Platform Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward the context window (system prompt, messages, tool results, tool definitions, output), and how it accumulates turn by turn in an agent loop. Use for: the context window and what persists between steps (O3).
- [Claude Platform Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official reference for the file-based memory tool: how notes written outside the context window persist across sessions, and the multisession pattern (progress log, checklist, read-on-start). Use for: notes as memory, and what persists between sessions (O3).
- [Pinecone: Retrieval-Augmented Generation (RAG)](https://www.pinecone.io/learn/retrieval-augmented-generation/)
  Clear, vendor-neutral explanation of chunking, embeddings, and similarity search as the mechanism behind retrieval tools. Use for: how an agent finds the right page in a long manual (O3).
- [Anthropic: Building effective AI agents](https://www.anthropic.com/research/building-effective-agents)
  Frames retrieval, tools, and memory as augmentations to a base model, and distinguishes workflows from agents. Use for: later objectives on workflows vs. agents, and as background for O3.

## Gaps

- No source yet on vector databases or embedding model choice in practice; not needed until a lesson goes deeper into retrieval implementation than "it returns the right chunk."
