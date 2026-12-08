# Agent Architecture Resources

## Knowledge

- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window ("all the text a language model can reference when generating a response, including the response itself"), what counts toward it (system prompt, every message, tool definitions and results, output), and "context rot" (accuracy and recall degrade as token count grows). Use for: what a token/context window is, why bigger isn't automatically better, what persists turn-to-turn within one conversation.
- [Claude Platform Docs: "Pricing"](https://platform.claude.com/docs/en/about-claude/pricing)
  Official per-model, per-million-token pricing for input and output tokens, plus a worked cost example. Use for: showing that cost scales directly with tokens sent and received.
- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's applied-AI team on why the context window is a scarce "attention budget," why long contexts degrade (context rot, quadratic attention cost), and the techniques agents use to manage it: compaction, structured note-taking, and sub-agents that return condensed summaries. Use for: context rot mechanism, note-taking as memory outside the window.
- [Claude Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official docs for Claude's memory tool: lets Claude read/write files that persist between separate conversations, client-side (the calling application owns the storage), with a worked multisession pattern (progress log read at the start of each new session). Use for: what must be deliberately saved to survive between sessions, notes/memory files as a form of memory distinct from retrieval.
- [IBM Think: "What is a context window?"](https://www.ibm.com/think/topics/context-window)
  Plain-language explainer: a token is the smallest unit a model processes (roughly 1.5 tokens per English word), and compute cost grows faster than linearly as context size grows ("input tokens double, processing power needs quadruple"). Use for: token-to-word ratio, cost/compute scaling with context size.
- [AWS: "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Official AWS explainer of RAG's steps: chunk documents, embed chunks and the query into vectors, match by similarity, and add only the matching passages to the prompt, instead of feeding a model the whole document set. Use for: how retrieval finds the right page of a long manual without loading the whole manual.

## Gaps

- No source yet on vector database choice or embedding model selection for a small-budget makerspace assistant; revisit if a future lesson needs to compare specific retrieval implementations.
