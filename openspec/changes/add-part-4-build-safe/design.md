## Context

See `proposal.md` — Why. Parts 1–3 (sequenced before this change) deliver the practical skills and the free-tier API helper (`shared/llm.py`, `GEMINI_API_KEY`, friendly missing-key skipping). Part 4 closes the course with lessons 16 ★ "Hallucination & how to verify", 17 ○ "Bias, privacy, cost", and 18 ★ "Capstone: build and share". No `course-structure` change is needed: Part 3's "Free-tier LLM API access for Part 3+ lessons" requirement already covers Part 4's key usage.

## Goals / Non-Goals

**Goals:**
- Deliver Lessons 16–18 as full lessons consistent with all lesson standards.
- Make Lesson 17 usable with no key at all; keep Lessons 16 and 18 validatable without a key via the Part 3 skip pattern.
- End with a capstone that turns the course's pieces into a small working, optionally shareable app with no paid hosting.

**Non-Goals:**
- Production-grade deployment, real hosting, user accounts, or security hardening.
- New spec changes, new Python package requirements in `requirements.txt` (Gradio is a documented optional install), or validator changes.

## Decisions

### 1. Lesson plan and coverage

| Lesson | Slug | Hands-on | Concepts & definitions introduced |
|---|---|---|---|
| 16 ★ | `16-hallucination` | (with key) ask the model about a bundled fictional/obscure subject and a fixed factual set; check claims against bundled source facts; compare ungrounded vs grounded answers | verification, evaluation (evals), benchmark, knowledge cutoff (hallucination, grounding, citation reused) |
| 17 ○ | `17-bias-privacy-cost` | key-free: analyze a bundled small outcome table for bias; privacy checklist classifying what may be shared; cost arithmetic (tokens × requests × price) | bias, fairness, training-data bias, privacy, personal data (PII), data governance, token cost, compute |
| 18 ★ | `18-capstone` | build "chat with your own notes": pasted notes → chunks → retrieval → (with key) cited answers → Gradio UI; checklist + reference app | application, user interface (UI), prototype, deployment, responsible AI checklist |

### 2. Lesson 16 — the fictional-subject demo

- The notebook asks the model about a **fictional subject defined only in the bundled source list** (e.g. a made-up course "fact file"). Without the source in the prompt, a model may answer confidently from nothing (a hallucination) or say it does not know; with the bundled facts placed in the prompt (grounded/RAG-style), the answer can be checked against the source list.
- Verification is presented as a checklist and a small scoring table (supported / wrong / unverifiable). The deterministic local parts — the bundled source list, the checklist, and a bundled example scoring — run key-free; API cells skip with the Part 3 friendly message.
- Evals and benchmarks are explained as "a fixed set of test questions you run again and again".

### 3. Lesson 17 — fully key-free

- Bias: a small bundled table with two groups and different outcome rates; learners compute the rates with everyday arithmetic and discuss data/label/objective sources of bias.
- Privacy: a checklist exercise classifying sample data items as personal data (PII) or safe to share.
- Cost: a token-cost calculator (tokens per request × requests per day × price per million tokens, plus a note on compute/energy), deterministic and asserted.
- Any optional API demo is clearly optional and skips without a key.

### 4. Lesson 18 — capstone app

- **App:** "chat with your own notes" — the learner can use bundled sample notes or paste their own; notes are chunked, retrieved with the Lesson 13 deterministic local similarity, and answered by the LLM with citations when the key is set; a Gradio UI wraps the ask box and answer display.
- **Gradio:** one documented bootstrap line (`%pip install -q gradio` in Colab; `pip install gradio` locally). The notebook imports Gradio inside a guard: if missing, it prints the setup line and skips the UI cell so validation and key-free runs still pass. No paid hosting; a Gradio share link is optional and temporary.
- **Completion:** `exercises.ipynb` is a capstone checklist of ≥6 observable items (notes loaded, chunks retrieved, answer with citations, verification step, privacy reminder shown, someone else can try it); `solutions.ipynb` holds a complete reference version of the app.
- **Theory:** pieces wired together (prompt → retrieval → citations → verification → guardrails), prototype vs production (security, evaluation, monitoring, cost, privacy), responsible-AI checklist, and a "Real vs Toy" note.

### 5. Docs, glossary, validation

- Root `README.md` marks 16–18 published (course map fully published) and updates the Part 4 coverage list if needed; `GLOSSARY.md` gains the new terms alphabetically.
- `scripts/validate.py` unchanged; Lessons 16 and 18 pass key-free via the skip pattern; Lesson 17 is fully deterministic.

## Risks / Trade-offs

- **Model may honestly say "I don't know" for the fictional subject** → the lesson frames both outcomes as learning points and tells learners what to look for in the README; grounding with the bundled facts then shows the difference.
- **Gradio API/version changes** → single bootstrap line, guarded import, and the app logic (retrieval/citations) is testable without Gradio; the UI is thin.
- **Sharing via temporary links may expire** → explicitly optional; checklist only requires the app to run in the notebook.
- **Bias example could feel contrived** → clearly label it as a teaching table illustrating how rates are computed and where bias enters.
- **Capstone scope creep** → fixed feature list and checklist; production concerns are discussed in theory only.

## Migration Plan

Greenfield addition after Part 3. Rollback: delete `lessons/16…18` folders and revert `README.md`, `GLOSSARY.md`.

## Open Questions

- The exact fictional subject for Lesson 16 and the sample notes for Lesson 18 — decided during authoring.
