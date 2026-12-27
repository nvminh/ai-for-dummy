## 1. Repo skeleton

- [x] 1.1 Initialize the git repository (`git init`) and add a `.gitignore` covering `.ipynb_checkpoints/`, `__pycache__/`, `.env`, and `.venv/`; verify `git status` shows no ignored artifacts
- [x] 1.2 Create `requirements.txt` (learner-facing: `jupyterlab`) and `requirements-dev.txt` (maintainer-facing: `nbclient`, `nbformat`); verify each installs in a fresh virtual environment and that `requirements.txt` contains no validation-only dependency
- [x] 1.3 Create root `README.md` with the four-part course map from design.md (★ core path, ○ optional, published/planned markers), the models-and-theories coverage per part from the coverage map, a link to `GLOSSARY.md`, a single "Start here" link to lesson 00, and the three runtime doors (Colab / JupyterLite / local); verify the map matches design.md, the coverage map is present, and the Start here link targets `lessons/00-hello-ai/`
- [x] 1.4 Create `shared/README.md` explaining that shared helpers for later lessons will live there; verify the folder exists and the file renders

## 2. Lesson 00 — README, seed text, definitions, theory

- [x] 2.1 Write the original ~100–150 word seed passage for the predictor and embed it in the lesson; verify the passage is original to the course and contains enough repeated words to produce a readable greedy chain
- [x] 2.2 Write `lessons/00-hello-ai/README.md` following the lesson README contract (objective → Colab badges for lesson and exercises → "What you'll do" → "Run it" for Colab and local → "You should see" → "What just happened" → "Concepts & Definitions" → "Theory in plain words" with "Real vs Toy" → "Now try" → optional "Try it with a real AI" callout); verify all sections are present in order and no jargon is used before its definition
- [x] 2.3 Author the Lesson 00 "Concepts & Definitions" term cards covering at least: artificial intelligence, machine learning, model, data (training text), pattern, prediction, probability, language model, next-word prediction, token (marked as a forward reference), random seed — each as `**term** — one-sentence plain definition`; verify every technical term used in the lesson is defined at or before first use
- [x] 2.4 Author the Lesson 00 "Theory in plain words" and "Real vs Toy" sections: counting-based next-word probability (pair count ÷ current-word count), why greedy selection can loop, why random selection adds variety, why more text improves estimates, and the Real-vs-Toy differences (words vs tokens, one-word context vs long context, count table vs learned weights/parameters, toy scale vs real LLM scale); verify the explanation uses at most everyday arithmetic and names no mechanism as magic
- [x] 2.5 Create root `GLOSSARY.md` as an alphabetical Markdown table (`Term | Plain definition | Introduced in`) containing an entry for every Lesson 00 term card linking to `lessons/00-hello-ai/README.md`; verify it is linked from the root README and every term card has a matching row

## 3. Lesson 00 — notebooks

- [x] 3.1 Author `lessons/00-hello-ai/lesson.ipynb` with the five-step flow — Run → See → Tweak → Name It → Understand (term cards, Theory in plain words, Real vs Toy) — using the stdlib-only next-word predictor (greedy with deterministic tie-break plus fixed-seed "adventurous" variant), kernel metadata set, no stored outputs; verify the notebook has no populated outputs and imports only standard library modules
- [x] 3.2 Add the final success-check cell to `lesson.ipynb` that asserts the deterministic greedy sentence and fixed-seed sentence and prints the success marker; verify running the notebook twice with nbclient yields identical outputs
- [x] 3.3 Author `lessons/00-hello-ai/exercises.ipynb` with at least three exercises (feed your own text, change adventurousness, break it on purpose) using TODO cells, and `lessons/00-hello-ai/solutions.ipynb` with the completed answers; verify `solutions.ipynb` executes top-to-bottom with no errors
- [x] 3.4 Copy the exact expected output into the "You should see" section of the lesson README and the matching markdown cell in `lesson.ipynb`; verify they match the actual verified run output

## 4. Validation tooling

- [x] 4.1 Implement `scripts/validate.py` that discovers `lessons/*/lesson.ipynb` and any `lessons/*/solutions.ipynb`, executes each headlessly with nbclient (with a timeout), prints a per-notebook pass/fail summary, and exits non-zero on any error or failed assertion; verify it passes on the healthy repo
- [x] 4.2 Add structural checks to `scripts/validate.py`: every lesson README contains "Concepts & Definitions" and "Theory in plain words" headings, root `GLOSSARY.md` exists and is linked from the root README, and every `**term**` card in a lesson's Concepts section has a row in `GLOSSARY.md` (case-insensitive); verify it passes on the healthy repo
- [x] 4.3 Verify failure detection: temporarily alter a cell or assertion so the expected output mismatches and remove a glossary row, confirm `scripts/validate.py` exits non-zero and names the failing lesson/cell or missing term, then restore the files
- [x] 4.4 Verify the learner path installs cleanly: in a fresh virtual environment install only `requirements.txt` and confirm a lesson notebook can be opened in Jupyter without any dev-only dependency

## 5. Publish and cross-door verification

- [x] 5.1 Create a public GitHub repository (with user approval) and push; replace the badge placeholder owner/repo with the real `<owner>/<repo>`; verify the "Open in Colab" badge opens the lesson notebook in Colab
- [ ] 5.2 Run `lesson.ipynb` top-to-bottom in Google Colab (online door) and in a local Jupyter in a fresh environment (local door); verify both complete with the same generated sentence and success marker
- [x] 5.3 Confirm JupyterLite compatibility by review: Lesson 00 imports only stdlib, performs no file I/O, no network calls, no `input()`, and no shell magics; record in the README that a hosted JupyterLite site is deferred to a later change
- [x] 5.4 Do a define-before-use review of Lesson 00's README and notebook: verify every technical term appears only after its plain-language definition, and that the "Concepts & Definitions", "Theory in plain words", and "Real vs Toy" sections in the notebook match the README
