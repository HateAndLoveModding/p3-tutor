# Agent architecture Resources

## Knowledge

- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Primary-vendor explanation of what the context window is, exactly what counts toward it (system prompt, messages, tool results, tool definitions, output), how it accumulates turn by turn, pricing/overflow behavior, and "context rot." Use for: the context window, what's kept within one run, cost and latency.
- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own guidance on just-in-time retrieval (lightweight identifiers fetched on demand) and the memory-tool pattern for writing/reading durable notes across sessions. Use for: what persists across sessions vs. not, retrieval as context management, notes/summaries as memory.
- [OpenAI Help: "What are tokens and how to count them?"](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
  Official definition of a token and the rough word-to-token ratio (1 token ≈ 0.75 words of English), plus how input/cached/output tokens are priced differently. Use for: token vs. word, cost-per-token basics.
- [Databricks: "End-to-End RAG Workflow: How Retrieval Augmented Generation Works"](https://www.databricks.com/blog/rag-workflow)
  Walks through chunking, embeddings, vector storage, and similarity search at query time; explicitly notes retrieval returns chunks (not whole documents) and names poor retrieval quality as the most common RAG failure mode. Use for: retrieval/RAG mechanics, chunk-size tradeoffs, retrieval's limits.

## Gaps

- No source yet specifically on designing a persisted "student training record" store (a small structured database) as opposed to document retrieval; the plan treats this as a straightforward application of the general notes/memory-tool pattern rather than finding a dedicated source. Worth a targeted search if a future lesson goes deeper on choosing a storage backend.
