# Agent architecture resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The primary source for context rot, compaction, structured note-taking, sub-agents, and the file-based memory tool. Use for: context and memory (O3), and later for anything about managing long-running or multi-agent work.
- [Anthropic docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the context window accumulates turn by turn, what counts toward it, and compaction/context-editing options. Use for: the mechanics of what's kept between steps of the agent loop (O3).
- [Anthropic docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Short reference definitions for context window, token, and RAG. Use for: checking wording on these terms before teaching or quizzing them.

## Gaps

- No source yet specifically on vector embeddings or chunking strategy mechanics for retrieval; the lesson on O3 only needed the high-level idea (search a chunked source, pull in the matching piece), not implementation detail. Worth filling if a later objective goes deeper into building a retrieval tool.
