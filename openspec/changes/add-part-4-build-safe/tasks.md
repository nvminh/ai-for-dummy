## 1. Lesson 16 — Hallucination & how to verify

- [x] 1.1 Write `lessons/16-hallucination/README.md` and `lesson.ipynb` (bundled fictional source facts, fixed factual questions via `shared/llm.py` with friendly missing-key skip, deterministic local verification checklist and example scoring, five-step flow, term cards, theory, Real vs Toy, success check); verify key-free run passes with local assertions
- [x] 1.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb` (example prompts + what to look for); verify solutions run clean key-free

## 2. Lesson 17 — Bias, privacy, cost

- [x] 2.1 Write `lessons/17-bias-privacy-cost/README.md` and `lesson.ipynb` (key-free bundled bias outcome table with computed rates, privacy PII checklist, deterministic token-cost calculator, five-step flow, term cards, theory, Real vs Toy, success check); verify the notebook completes with no API key and outputs are deterministic
- [x] 2.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`; verify solutions run clean key-free

## 3. Lesson 18 — Capstone

- [x] 3.1 Write `lessons/18-capstone/README.md` and `lesson.ipynb` ("chat with your own notes": bundled sample notes or pasted notes → chunking → deterministic local retrieval → with-key cited answers via `shared/llm.py` → guarded Gradio UI with the single documented bootstrap line `%pip install -q gradio`; optional temporary share; five-step flow, term cards, theory prototype-vs-production + responsible-AI checklist, Real vs Toy, success check); verify key-free and Gradio-free runs pass with local assertions
- [x] 3.2 Author `exercises.ipynb` (capstone checklist with ≥6 observable items) and `solutions.ipynb` (complete reference app); verify solutions run clean key-free
- [x] 3.3 Update root `README.md` course map so all lessons 00–18 are marked published and add the capstone's optional Gradio install note; verify links resolve

## 4. Glossary, spec check

- [x] 4.1 Add every Lesson 16–18 term card to `GLOSSARY.md` alphabetically with links; verify alphabetical order and full term-card coverage
- [x] 4.2 Verify Part 4 relies on Part 3's API-key rules (no `course-structure` delta needed) and run `openspec validate add-part-4-build-safe --strict`; verify it passes

## 5. Validation, review, publish

- [x] 5.1 Run `python scripts/validate.py` in the dev environment with no API key and confirm all Lesson 16–18 notebooks execute headlessly and pass structure checks; verify no key is printed anywhere
- [x] 5.2 Do a define-before-use review of Lessons 16–18 READMEs and notebooks; verify term cards, theory, Real vs Toy, and "You should see" match between README and notebooks
- [ ] 5.3 Commit the lessons, glossary, README and change artifacts and push to `origin main`; verify the Lesson 16–18 Colab badge URLs return 200 and the GitHub READMEs render
