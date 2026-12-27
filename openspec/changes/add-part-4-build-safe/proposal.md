## Why

Part 4 (Build & Be Safe) closes the course: learners learn to catch and verify hallucination, understand bias, privacy and cost, and build a small shareable application that ties together prompting, RAG and verification. It delivers the final roadmap lessons: **16 "Hallucination & how to verify"** (★), **17 "Bias, privacy, cost"** (○), and **18 "Capstone: build and share"** (★).

## What Changes

- Add **Lesson 16 — Hallucination & how to verify**: use the free LLM API to gather claims, verify them against a bundled source list, learn grounding, citations, evals/benchmarks and a repeatable verification checklist.
- Add **Lesson 17 — Bias, privacy, cost** (○): where bias comes from, fairness, personal data and privacy, data governance, cost and compute estimation with everyday arithmetic; works without an API key (checklists and calculations), with optional API demos.
- Add **Lesson 18 — Capstone: build and share**: build "chat with your own notes" — chunk + embed + retrieve + answer with citations, wrapped in a simple Gradio UI — using the free API key rules from Part 3; optionally share via a temporary Gradio link. No paid hosting.
- Update root `README.md` (mark 16–18 published; the course map is now fully published), `GLOSSARY.md` (new terms), and note the capstone's single Gradio bootstrap install line in its README.
- Reuse the Part 3 `course-structure` API-key rules and `shared/llm.py`; no further `course-structure` changes are needed.

## Capabilities

### New Capabilities
- `lesson-16-hallucination`: Lesson 16 — single objective, free-API fact-checking against bundled sources, five-step flow, definitions (hallucination, grounding, verification, citation, evals, benchmark, knowledge cutoff), basic-perspective theory, exercises, success check.
- `lesson-17-bias-privacy-cost`: Lesson 17 — single objective, bias/privacy/cost checklists and cost arithmetic (no API key required), five-step flow, definitions (bias, fairness, training-data bias, privacy, personal data, data governance, token cost, compute), basic-perspective theory, exercises, success check.
- `lesson-18-capstone`: Lesson 18 — single objective, build and optionally share "chat with your own notes" (Gradio UI, RAG, citations), five-step flow, definitions (application, UI, prototype, deployment, responsible-AI checklist), basic-perspective theory, exercises/checklist, success check.

### Modified Capabilities
<!-- None: Part 4 relies on the `course-structure` API-key rules added by `add-part-3-llm-building`. -->

## Impact

- New files: `lessons/16-hallucination/`, `lessons/17-bias-privacy-cost/`, `lessons/18-capstone/` — each with `README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`.
- Updated files: `README.md`, `GLOSSARY.md`.
- Runtime: Lesson 16 and 18 use the free `GEMINI_API_KEY` (friendly skip when missing); Lesson 17 needs no key. The capstone may use one documented Colab bootstrap line (`%pip install -q gradio`); sharing is optional and no paid hosting is required.
- No changes to `example-validation`; `scripts/validate.py` continues to handle all lesson notebooks.
