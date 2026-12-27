# shared/

Shared helpers for lessons live here — small utilities that hide boilerplate so every example stays short and focused.

- **`llm.py`** — a tiny standard-library-only helper for calling a free-tier LLM API (Google AI Studio / Gemini). Used by Part 3 lessons (10–15) and Part 4.
  - `have_key()` — whether `GEMINI_API_KEY` is set in the environment.
  - `ask(prompt, system=..., temperature=..., max_tokens=...)` — send one prompt, get the reply text.
  - `embed(texts)` — get embedding vectors for a list of texts.
  - `KEY_HELP` — friendly instructions for getting a free API key; `LLMError` — a readable error.
  - The key is read only from the `GEMINI_API_KEY` environment variable (Colab Secrets or a local `.env`). It is never printed or stored in this file.

Lesson 00 does not use this folder: it runs on the Python standard library alone.
