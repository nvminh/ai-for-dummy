## Why

Complete beginners want to understand and build with AI, but most courses lose them before the first "aha" — heavy math upfront, local environment setup, paid APIs, or opaque theory. There is an opportunity to build an example-first course ("for dummies") where every lesson is a tiny thing you run first and understand second, runnable either in a free online executor (Google Colab / JupyterLite) or locally. The course must also leave learners with a genuine understanding of how models work: every definition and theory the course touches is covered exhaustively, but always explained from a basic, intuition-first perspective — nothing left as magic. Rather than commit to a 25-lesson curriculum on faith, we prove the format end-to-end with one pilot lesson and the repo skeleton that future lessons will reuse.

## What Changes

- Establish the course repo skeleton: a top-level `README.md` course map (4-part roadmap, core path + optional extras, models-and-theories coverage per part), `lessons/<nn-slug>/` folders, `shared/` helpers folder, `requirements.txt` for the local path, `scripts/validate.py` for example validation, and a root `GLOSSARY.md` course-wide glossary.
- Define the lesson anatomy contract every lesson follows: `README.md` (math-free explanation), `lesson.ipynb` (the runnable example with an "Open in Colab" badge), `exercises.ipynb` ("try it yourself" with TODOs), and an explicit "you should see…" success check.
- Adopt the "exhaustive coverage, basic presentation" standard: every lesson includes a "Concepts & Definitions" section (every new term defined in plain language before use) and a "Theory in plain words" section (the mechanism step by step, an everyday analogy, optional everyday arithmetic, and a "Real vs Toy" note on what the simplified version leaves out) — with every defined term recorded in `GLOSSARY.md`.
- Deliver **Lesson 00 — Hello, AI** as the pilot: a zero-dependency, pure-Python next-word predictor (a miniature language model) that runs unchanged in Google Colab, JupyterLite, and local Jupyter, needs no API key, no installs, and no GPU — together with the definitions and basic-perspective theory of next-word prediction.
- Add notebook validation that executes lesson notebooks headlessly and asserts their expected outputs, so examples cannot silently rot; plus structural checks that required lesson sections and glossary entries exist.
- Record the course-wide defaults (audience, scope, runtime strategy, free executors, theory standard) in the design so later changes build on them without re-deciding.

## Capabilities

### New Capabilities
- `course-structure`: The repo-level course map, lesson folder contract, runtime entry points (Colab badge, local instructions, JupyterLite compatibility), the lesson anatomy every lesson must satisfy, and the per-lesson Concepts & Definitions, Theory in plain words, and course-wide glossary requirements.
- `pilot-lesson-hello-ai`: The behavioral requirements of Lesson 00 — its learning objective, the runnable next-word predictor example, tweak/exercise flow, definitions and basic-perspective theory coverage, expected outputs, and zero-install/zero-key runtime targets.
- `example-validation`: Automated, headless execution of lesson notebooks with deterministic seeds and assertions on the "you should see…" outputs, runnable from a single command, plus structural checks that required lesson sections and glossary entries exist.

### Modified Capabilities
<!-- None: greenfield repo with no existing specs. -->

## Impact

- New files only: `README.md`, `GLOSSARY.md`, `lessons/00-hello-ai/` (`README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`), `shared/`, `requirements.txt`, `requirements-dev.txt`, `scripts/validate.py`.
- No existing code, APIs, or dependencies are affected — the repo currently contains only the OpenSpec scaffold.
- Runtime/dependency footprint: Lesson 00 uses the Python standard library only; validation tooling adds notebook execution dependencies (e.g. `nbclient`) for maintainers, not learners.
- Repo is not yet a git repository; the pilot includes initializing git and (if published) pushing to GitHub so the "Open in Colab" badge URL resolves. JupyterLite static hosting is deferred to a later change; the pilot only guarantees JupyterLite-compatible content.
