## 1. Shared LLM helper and key documentation

- [ ] 1.1 Implement `shared/llm.py` using only the Python standard library: `have_key()`, `ask(prompt, system=None, temperature=None, max_tokens=None)`, `embed(texts)`, and a friendly `LLMError`; reads `GEMINI_API_KEY` only, never prints or stores the key, converts HTTP/rate-limit errors into short readable messages; verify with no key `have_key()` is False and `ask()` raises the friendly message (no secret printed)
- [ ] 1.2 Update `shared/README.md` to describe `llm.py` and add the free API key setup section to the root `README.md` (Colab Secrets / local `.env`, never committed); verify `.env` stays git-ignored and the instructions mention no payment details
- [ ] 1.3 Verify the free provider endpoint/model constant against the current free tier at build time (single constant in `shared/llm.py`); record the model id in the design/README

## 2. Lesson 10 — How an LLM predicts the next token

- [ ] 2.1 Write `lessons/10-next-token/README.md` and `lesson.ipynb` (deterministic tokenization demo + with-key temperature comparison, five-step flow, term cards, theory, Real vs Toy, friendly missing-key skip, success check); verify key-free run skips API with friendly message and still passes assertions; verify sections/define-before-use
- [ ] 2.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb` (example prompts + what to look for); verify solutions run clean key-free

## 3. Lesson 11 — Prompting patterns

- [ ] 3.1 Write `lessons/11-prompting-patterns/README.md` and `lesson.ipynb` (zero-shot vs few-shot vs chain-of-thought vs system/role prompts with key, prompt-template assertions local, five-step flow, term cards, theory, Real vs Toy, success check); verify key-free run passes
- [ ] 3.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 4. Lesson 12 — Structured output & function calling

- [ ] 4.1 Write `lessons/12-structured-output/README.md` and `lesson.ipynb` (JSON schema extraction + validation, two local tools with a tiny function-calling loop, local JSON parsing/validation assertions, five-step flow, term cards, theory, Real vs Toy, success check); verify key-free run passes
- [ ] 4.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 5. Lesson 13 — RAG

- [ ] 5.1 Write `lessons/13-rag/README.md` and `lesson.ipynb` (bundled original notes, chunking, deterministic local similarity retrieval fallback, with-key grounded answer with citations + API embeddings comparison, five-step flow, term cards, theory, Real vs Toy, success check); verify key-free run passes with the fixed top-chunk assertion
- [ ] 5.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 6. Lesson 14 — A tiny agent (optional)

- [ ] 6.1 Write `lessons/14-agent/README.md` and `lesson.ipynb` (agent loop with 2–3 local tools, JSON tool choice, max-steps guardrail, local tool assertions, friendly skip without key, five-step flow, term cards, theory, Real vs Toy, success check); verify key-free run passes
- [ ] 6.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 7. Lesson 15 — Fine-tuning & open models (optional)

- [ ] 7.1 Write `lessons/15-finetuning-open-models/README.md` and `lesson.ipynb` (deterministic prompt → RAG → fine-tune decision guide, local Ollama section via `localhost:11434` with friendly skip when absent, terms, theory, Real vs Toy, success check); verify key-free and Ollama-free run passes
- [ ] 7.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 8. Glossary, course map, spec check

- [ ] 8.1 Add every Lesson 10–15 term card to `GLOSSARY.md` alphabetically with links; verify alphabetical order and full term-card coverage
- [ ] 8.2 Update root `README.md` to mark Lessons 10–15 **published** with links; verify links resolve and the Part 3 coverage list matches
- [ ] 8.3 Verify the `course-structure` delta matches what is implemented (API-key exception for one-click entry; free-tier key requirement) and run `openspec validate add-part-3-llm-building --strict`; verify it passes

## 9. Validation, review, publish

- [ ] 9.1 Run `python scripts/validate.py` in the dev environment with no API key and confirm all Lesson 10–15 notebooks execute headlessly and pass structure checks; verify no key is printed anywhere in outputs
- [ ] 9.2 Do a define-before-use review of Lessons 10–15 READMEs and notebooks; verify term cards, theory, Real vs Toy, and "You should see" match between README and notebooks
- [ ] 9.3 Commit the lessons, `shared/llm.py`, glossary, README and change artifacts and push to `origin main`; verify the Lesson 10–15 Colab badge URLs return 200 and the GitHub READMEs render
