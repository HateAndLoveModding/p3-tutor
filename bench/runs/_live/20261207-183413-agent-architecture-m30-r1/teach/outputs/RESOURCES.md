# Agent architecture Resources

## Knowledge

- [Claude Platform Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward a model's context window (system prompt, messages, tool defs and results, output), how window size varies by model, and "context rot." Use for: anything about token budgets, what a single request can hold, and why more context isn't automatically better.
- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Explains compaction, structured note-taking as memory outside the context window, and progressive disclosure / just-in-time retrieval. Use for: how agents manage long-running tasks and decide what to keep in context versus store and fetch later.
- [Claude Platform Docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Concrete, working spec for an agent that writes and reads back files across sessions, including the "multisession" pattern for recovering state in a new session. Use for: designing what an assistant should save between visits and when it reads it back.
- [AWS: "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Vendor-neutral explanation of retrieval as a general pattern: a query encoder, a retriever, and a generator conditioning on retrieved text. Use for: explaining retrieval as a concept independent of any one tool.

## Gaps

- No source yet on how to design a retrieval index itself (chunking a manual, embeddings, keyword vs. semantic search) — the current lessons treat the search tool as a given. Worth finding before a lesson that goes deeper into building `search_manuals`.
