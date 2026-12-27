## Why

Part 3 (Language Models & Building) turns learners from chat-AI users into builders: calling a real LLM from Python with a free API key, writing prompting patterns in code, getting structured output and function calls, building a small RAG app, a tiny agent, and knowing when fine-tuning or an open local model is the right tool. It delivers roadmap lessons **10 "How an LLM predicts the next token"** (★), **11 "Prompting patterns (zero-shot, few-shot, chain-of-thought)"** (★), **12 "Structured output & function calling"** (★), **13 "RAG: chat with your own documents"** (★), **14 "A tiny agent"** (○), and **15 "When to fine-tune / run open models (Ollama)"** (○). Because these lessons need a free API key, the `course-structure` spec needs two explicit updates and the repo needs a small shared helper.

## What Changes

- Add `shared/llm.py`: a tiny stdlib-only helper (`ask(...)`, embeddings helper) that calls a free-tier LLM API (Google AI Studio / Gemini REST) using `urllib.request` — reads the key from `GEMINI_API_KEY` (Colab Secrets helper or local `.env`), never hard-codes it, and raises a clear friendly message when the key is missing.
- Add **Lessons 10–15** as full lessons (README, lesson/exercises/solutions notebooks) following the established lesson standards: tokens/embeddings/attention/transformer/sampling, prompting patterns in code, JSON structured output + function calling, RAG over bundled documents, a tiny tool-using agent, and fine-tuning-vs-prompting/RAG plus Ollama hands-on.
- Update root `README.md` (mark 10–15 published), `GLOSSARY.md` (new terms), and add a short "Setting up your free API key" section shared by Part 3 lesson READMEs.
- Modify `course-structure` → "One-click online entry": entering a free API key in Colab Secrets is an allowed documented step for Part 3+ lessons; notebooks print a friendly message (not a raw error) when the key is missing.
- Add `course-structure` requirement **"Free-tier LLM API access for Part 3+ lessons"**: free-tier API only, no paid account, key from Colab Secrets or an environment variable / git-ignored `.env`, never committed or echoed.

## Capabilities

### New Capabilities
- `lesson-10-next-token`: Lesson 10 — single objective, free-API example comparing temperature/sampling and counting tokens, five-step flow, definitions (tokenization, token embedding, positional encoding, self-attention, transformer, pre-training, sampling, alignment), basic-perspective theory, exercises, success check.
- `lesson-11-prompting-patterns`: Lesson 11 — single objective, programmatic zero-shot vs few-shot vs chain-of-thought comparison, five-step flow, definitions (zero-shot, few-shot prompting, chain-of-thought, system instruction, prompt template), theory, exercises, success check.
- `lesson-12-structured-output`: Lesson 12 — single objective, JSON schema validation and function calling with a toy tool, five-step flow, definitions (structured output, JSON, JSON schema, function/tool calling, tool, validation), theory, exercises, success check.
- `lesson-13-rag`: Lesson 13 — single objective, mini RAG over bundled documents (chunk → embed → retrieve → answer with citations), five-step flow, definitions (RAG, chunking, embedding, vector search, retrieval, grounding, citation), theory, exercises, success check.
- `lesson-14-agent`: Lesson 14 — single objective, tiny agent loop with local tools and a max-steps guardrail, five-step flow, definitions (agent, tool, agent loop, guardrail), theory, exercises, success check.
- `lesson-15-finetuning-open-models`: Lesson 15 — single objective, when to fine-tune vs prompt/RAG, plus running a small open model with Ollama, five-step flow, definitions (fine-tuning, LoRA, quantization, open-weights model, closed model, local runtime), theory, exercises, success check.

### Modified Capabilities
- `course-structure`: "One-click online entry" is modified to allow the documented free-API-key setup step for Part 3+ lessons and require a friendly message when the key is missing; new requirement "Free-tier LLM API access for Part 3+ lessons" is added.

## Impact

- New files: `shared/llm.py`; `lessons/10-next-token/`, `lessons/11-prompting-patterns/`, `lessons/12-structured-output/`, `lessons/13-rag/`, `lessons/14-agent/`, `lessons/15-finetuning-open-models/`.
- Updated files: `README.md`, `GLOSSARY.md`; `shared/README.md` updated to describe `llm.py`.
- Runtime: Part 3 lessons need network access and a free API key (`GEMINI_API_KEY`) — the first lessons in the course that do. API-dependent notebook cells are skipped with a friendly message when the key is missing, so `scripts/validate.py` still executes every notebook without secrets; the deterministic local assertions still run.
- No new Python package dependencies for the API helper (stdlib `urllib.request`); Lesson 15 additionally documents an optional local Ollama install.
