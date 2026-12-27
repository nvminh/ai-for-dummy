## Context

See `proposal.md` — Why. Lessons 00–01 taught what a language model is and how to prompt one; Parts 1–2 (sequenced before this change) gave learners classical ML and neural networks. Part 3 is the first part that calls a real LLM from code: lessons 10 ★, 11 ★, 12 ★, 13 ★, 14 ○, 15 ○. Main `course-structure` currently says Colab lessons run with no config; that needs an explicit exception for free API keys.

## Goals / Non-Goals

**Goals:**
- Deliver Lessons 10–15 with a shared, tiny, stdlib-only LLM helper (`shared/llm.py`) and free-tier API key handling (Colab Secrets / local `.env`), never committing or printing keys.
- Keep the notebooks validatable without secrets: API-dependent cells skip with a friendly message when the key is missing, while deterministic local parts and their assertions still run.
- Update `course-structure` for API-key lessons ("One-click online entry" modified; "Free-tier LLM API access for Part 3+ lessons" added).

**Non-Goals:**
- Paid APIs, provider comparisons, or SDK dependencies; GPU or fine-tuning services; hosted vector databases; a real agent framework.
- Changing `example-validation` or `scripts/validate.py` behavior — validation stays one command and runs without a key.

## Decisions

### 1. Provider and shared helper

- **Provider:** Google AI Studio (Gemini) free tier as the one primary provider; the model id and REST endpoint live as constants in one place (`shared/llm.py`), verified at build time. READMEs mention that other free providers exist but the lesson code uses this one.
- **Helper:** `shared/llm.py` uses only the Python standard library (`urllib.request`, `json`, `os`):
  - `have_key()` — whether `GEMINI_API_KEY` is set.
  - `ask(prompt, *, system=None, temperature=None, max_tokens=None)` — returns the reply text; raises a friendly `LLMError` explaining how to set the key when missing.
  - `embed(texts)` — returns embedding vectors for Lesson 13 (when the key is set).
  - It never prints or stores the key; HTTP/rate-limit errors become short readable messages.
- **Key setup:** `GEMINI_API_KEY` environment variable. In Colab, a small documented bootstrap cell reads it from Colab Secrets (`from google.colab import userdata; os.environ["GEMINI_API_KEY"] = userdata.get("GEMINI_API_KEY")`) or the README tells learners to add the secret; locally, export it or put it in `.env` (`.gitignore` already ignores `.env`). No API key is committed anywhere.
- **Missing key behavior:** each notebook starts with a key-check cell that prints a friendly "how to get and set your free key" message when the key is absent; API cells check `have_key()` and skip; deterministic local assertions and the success marker still run so `scripts/validate.py` passes without secrets.

### 2. Lesson plan and coverage

| Lesson | Slug | Hands-on | Concepts & definitions introduced |
|---|---|---|---|
| 10 ★ | `10-next-token` | deterministic toy tokenization demo + (with key) same prompt at low vs high temperature | tokenization, token embedding, positional encoding, self-attention, transformer, pre-training, sampling (top-k, top-p), alignment (RLHF/DPO) |
| 11 ★ | `11-prompting-patterns` | (with key) same task under zero-shot, few-shot, chain-of-thought, system/role prompts; prompt templates locally | zero-shot prompting, few-shot prompting, chain-of-thought prompting, system instruction (role prompt), prompt template |
| 12 ★ | `12-structured-output` | (with key) extract JSON per schema + validate; two local tools with JSON schemas and a tiny function-calling loop | structured output, JSON, JSON schema, parsing, validation, function calling (tool calling), tool |
| 13 ★ | `13-rag` | mini RAG over bundled original notes: chunk → retrieve → answer with citations; local similarity fallback; (with key) grounded answer + API embeddings comparison | retrieval-augmented generation (RAG), chunking, vector search, retrieval, grounding, citation |
| 14 ○ | `14-agent` | tiny agent loop with 2–3 local tools (calculator, bundled lookup, word counter) and a max-steps guardrail | agent, tool, agent loop (plan–act–observe), guardrail, step limit |
| 15 ○ | `15-finetuning-open-models` | decision guide (prompt → RAG → fine-tune) + local Ollama section (detect `http://localhost:11434`, skip with setup message if absent) | fine-tuning, LoRA, quantization, open-weights model, closed model, local model runtime (Ollama) |

### 3. Structured output and tool calling via JSON

- Lessons 12 and 14 implement "function calling" by instructing the model to reply with a JSON object (`{"tool": ..., "arguments": {...}}`) and parsing/validating it with `json` — a uniform, understandable pattern that works through the plain REST helper. The theory explains that real APIs also offer native tool-calling fields and that this is the same underlying idea.

### 4. RAG (Lesson 13)

- Bundled original notes (no download). Chunking by paragraph/sentence range.
- **Local retrieval fallback:** word-overlap / TF-IDF cosine similarity (pure Python + numpy), deterministic and key-free — this is what the notebook's local assertions test (top chunk for a fixed question). When the key is set, the lesson also shows API embeddings for the same comparison, so embeddings-based retrieval is taught without making validation depend on the network.

### 5. Lesson 15 (optional)

- The decision guide is deterministic and key-free. The Ollama hands-on uses Ollama's local HTTP API via `urllib` (`/api/generate`); the README documents the local install (`ollama pull <small model>`), notes the model download and RAM needs, and the notebook checks whether Ollama is reachable and skips gracefully with setup instructions when it is not.

### 6. Spec changes, docs, and validation

- `course-structure` delta: MODIFIED "One-click online entry" (free API key in Colab Secrets is an allowed documented step; friendly message when missing) and ADDED "Free-tier LLM API access for Part 3+ lessons" (free tier only, key from Secrets/env/`.env`, never hard-coded/committed/printed, README key instructions, graceful missing-key behavior).
- Root `README.md` marks 10–15 published; `GLOSSARY.md` gains the new terms; `shared/README.md` describes `shared/llm.py`; no new Python packages (stdlib only); `requirements.txt` already has numpy/scikit-learn from Part 1.
- `scripts/validate.py` stays unchanged: without `GEMINI_API_KEY` notebooks execute the local paths and skip API cells; with a key the API cells run too.

## Risks / Trade-offs

- **Provider/model names and free-tier quotas change** → one provider constant in `shared/llm.py`, verified at build time; small prompts; friendly error messages for rate limits.
- **Non-deterministic API replies** → never assert exact model text; assert only deterministic local computations (templates, JSON parsing/validation, retrieval results, tool functions, metric math) and describe reply characteristics in "You should see".
- **Learners forget the key or paste it into a notebook cell** → READMEs show Colab Secrets / `.env`; the helper reads only the environment variable; a dedicated "keep your key secret" note; `.env` already git-ignored.
- **JupyterLite cannot run Part 3 lessons** (network + key) → Part 3 lessons target Colab and local Python only; the spec amendment reflects this.
- **Lesson 15 needs a local install** → it is an optional lesson; every other part of the notebook runs without Ollama.

## Migration Plan

Greenfield addition after Part 2. Rollback: delete `lessons/10…15` folders and `shared/llm.py`, revert `README.md`, `GLOSSARY.md`, `shared/README.md`, and the `course-structure` changes.

## Open Questions

- Exact Gemini model id / REST path at build time (single constant; verify against current free tier).
- Exact bundled notes text and sample questions for Lesson 13 and the tools for Lesson 14 — decided during authoring.

## Implementation Notes

- Verified at build time (2026-12-27): Google AI Studio's REST base is
  `https://generativelanguage.googleapis.com/v1beta/models`, authenticated with the
  `x-goog-api-key` header. `shared/llm.py` uses `MODEL = "gemini-flash-latest"` (a
  rolling alias for the current free-tier Flash model, so the course survives model
  renames) and `EMBED_MODEL = "gemini-embedding-001"`. Both are single constants in
  `shared/llm.py` — change them there if the free tier changes.
