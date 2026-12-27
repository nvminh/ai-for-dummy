## Context

See `proposal.md` — Why. The repository is greenfield: the only files are the OpenSpec scaffold (`openspec/`) and a `.claude/` folder, and it is not yet a git repository. No existing tech stack or conventions constrain the design.

Defaults confirmed for the course as a whole:

- **Audience:** complete beginners (non-coders who have used a chat AI at most), end goal "build things".
- **Format:** Markdown lessons + Jupyter notebooks in this repo, in English.
- **Scope:** a ~12-lesson core path with optional extras, organized in four parts.
- **Runtime strategy:** free executors only. Google Colab is the default online door; JupyterLite is the no-account door for Parts 0–2; local Python is the optional offline path.
- **Theory depth:** exhaustive coverage of the definitions and theories behind the models, always from a basic (intuition-first, everyday-arithmetic) perspective — comprehensive coverage, basic presentation.
- **Sequencing:** prove the format with a single pilot lesson before writing the rest.

## Goals / Non-Goals

**Goals:**
- Deliver Lesson 00 "Hello, AI" runnable unchanged in Colab, JupyterLite, and local Jupyter.
- Establish the repo skeleton (course map README, lesson anatomy, glossary, validation script) that every later lesson reuses.
- Cover all key definitions and theory for each model the course touches via the theory ladder (definition → analogy → mechanism → tiny math → real-vs-toy), with no advanced-math prerequisites.
- Keep the pilot's learner experience at zero installs, zero keys, zero accounts beyond the executor, zero GPU.

**Non-Goals:**
- Building lessons 01+ or the full curriculum (only the roadmap and coverage map are written down).
- A separate math-heavy theory track or textbook appendix — theory lives inside lessons and the glossary; optional "go deeper" callouts may be added later.
- Hosting/building the JupyterLite static site (deferred; Lesson 00 only has to be *compatible*).
- Any lesson that calls a real LLM API or manages API keys — that starts in Part 3.
- A website/Jupyter Book, video scripts, or translations.
- CI provider configuration (the validator runs locally first; wiring it to CI is a later change).

## Decisions

### 1. Course roadmap (tentative, recorded for coherence)

Four parts; ★ = core path (~12 lessons), ○ = optional extras. Only lesson 00 ships in this change. The models and theories each part must cover are listed in decision 2.

| Part | Lesson | Type |
|---|---|---|
| 0 Hello, AI | 00 Hello, AI — build a next-word predictor in pure Python | ★ pilot |
| 0 Hello, AI | 01 Using a chat AI well (browser only, no code) | ○ |
| 1 Classical ML | 02 A machine that learns from examples (first classifier) | ★ |
| 1 Classical ML | 03 Overfitting: passing the test, failing real life | ○ |
| 1 Classical ML | 04 Why accuracy lies (evaluation) | ★ |
| 2 Neural Nets | 05 A neuron by hand | ★ |
| 2 Neural Nets | 06 A neural network from scratch (digits) | ★ |
| 2 Neural Nets | 07 The same network in PyTorch | ★ |
| 2 Neural Nets | 08 Transfer learning: a giant model in 10 lines | ○ |
| 2 Neural Nets | 09 Embeddings: meaning as numbers | ★ |
| 3 LLMs & Building | 10 How an LLM predicts the next token | ★ |
| 3 LLMs & Building | 11 Prompting patterns (zero-shot, few-shot, CoT) | ★ |
| 3 LLMs & Building | 12 Structured output & function calling | ★ |
| 3 LLMs & Building | 13 RAG: chat with your own documents | ★ |
| 3 LLMs & Building | 14 A tiny agent | ○ |
| 3 LLMs & Building | 15 When to fine-tune / run open models (Ollama) | ○ |
| 4 Build & Be Safe | 16 Hallucination & how to verify | ★ |
| 4 Build & Be Safe | 17 Bias, privacy, cost | ○ |
| 4 Build & Be Safe | 18 Capstone: build and share | ★ |

Part 3+ lessons will use a free LLM API key (Google AI Studio/Gemini or Groq free tiers), stored in Colab Secrets or a local `.env` and never committed. That is out of scope here.

### 2. Theory & definitions policy: exhaustive coverage, basic perspective

**Principle:** coverage is exhaustive; presentation is basic. Every model family, term, and mechanism the course touches gets explained — nothing is left as magic — but always through intuition, analogy, and everyday arithmetic.

**The theory ladder** — every model, term, and mechanism gets all five rungs:

1. **Definition** — one plain sentence: "what it is".
2. **Analogy** — something from everyday life.
3. **Mechanism** — step by step: what happens to the data.
4. **Tiny math** — everyday arithmetic only (counting, ratios, averages, percentages), optional. A simple formula is allowed only when it clarifies, and is always translated into words.
5. **Real vs Toy** — where the simplified version differs from the real system.

**Per-lesson presentation:**

- "Concepts & Definitions": term cards formatted as `**term** — one-sentence plain definition`, listed under the lesson README heading. Define-before-use: a term may be defined in the current lesson or an earlier one, never used before it is defined.
- "Theory in plain words": rungs 1–4 applied to the lesson's mechanism.
- "Real vs Toy": rung 5, a short callout.
- Every defined term is added to the root `GLOSSARY.md` in alphabetical order. Entries use a Markdown table `| Term | Plain definition | Introduced in |` so the validator can check that every term card has a glossary row.

**Coverage map (what "all possible" means concretely):**

| Part | Models & theories covered (basic perspective) |
|---|---|
| 1 Classical ML | AI vs ML vs deep learning; supervised, unsupervised, reinforcement learning; data, features, labels; linear regression; logistic regression; k-nearest neighbors; decision tree & random forest; naive Bayes; k-means; SVM; loss/error; overfitting & underfitting; train/test split; accuracy, precision, recall, F1, confusion matrix |
| 2 Neural nets | neuron/perceptron; weights, bias, activation; multilayer perceptron; loss; gradient descent; backpropagation; learning rate; epochs & batches; regularization/dropout; CNN; RNN/LSTM; embeddings; autoencoder; GAN; diffusion; parameters vs hyperparameters |
| 3 LLMs | tokens & tokenization (BPE intuition); token embeddings; positional encoding; attention (Q/K/V intuition); transformer; pre-training; instruction tuning (SFT); alignment (RLHF/DPO intuition); sampling (greedy, temperature, top-k, top-p); context window; prompting patterns; structured output & function calling; RAG & vector similarity search; fine-tuning (LoRA intuition); quantization; open vs closed models; agents & tools; multimodal models |
| 4 Build & be safe | hallucination; evals & benchmarks; bias & fairness; privacy; cost & compute; guardrails/safety; model cards |

**Lesson 00 instance:** definitions for artificial intelligence, machine learning, model, data (training text), pattern, prediction, probability, language model, next-word prediction, token (forward reference), random seed. Theory: the chance a word comes next is estimated from how often it followed the current word (pair count ÷ current-word count); greedy selection can loop; random selection adds variety; more text improves estimates; Real-vs-Toy differences (words vs tokens, one-word context vs long context, count table vs learned weights/parameters, toy scale vs real LLM scale).

### 3. Pilot example: a pure-Python next-word predictor

**Chosen:** build a bigram-style next-word predictor from a short original passage embedded in the notebook, using only the Python standard library.

- **Why:** it is the smallest honest "language model". It delivers the aha ("an AI just predicts what comes next from patterns it saw") with zero dependencies, zero network, zero keys — so the same notebook runs in Colab, JupyterLite, and local Jupyter.
- **Alternatives considered:**
  - *Call a free LLM API in 5 lines* — rejected for the pilot: needs an account + API key (friction and leak risk for beginners), browser/CORS issues in JupyterLite, network dependency, and non-deterministic output that is hard to validate.
  - *Pretrained image classifier* — rejected: requires an ML library and model-weight downloads, so it fails JupyterLite and adds install friction.
  - *scikit-learn classifier on toy data* — rejected: third-party dependency, and less directly connected to what learners mean by "AI" today.
- **Flow inside the notebook (five steps):**
  - **RUN:** tokenize text simply (lowercase word matching), count which word follows which, generate words from a seed word. Generation is greedy (most frequent next word, deterministic tie-break) plus a seeded `random.Random(SEED)` "adventurous" variant.
  - **SEE:** the greedy output is repetitive/loopy (a teaching moment); the seeded variant reads more like text.
  - **TWEAK:** change exactly one thing — seed word, "adventurousness" (randomness), or the training text.
  - **NAME IT:** "AI learns patterns from examples and predicts what comes next; a language model is a next-word predictor at massive scale."
  - **UNDERSTAND:** Concept & Definition term cards, Theory in plain words (counting-based probability, looping vs sampling, more data helps), and the Real vs Toy note.
- **Seed text:** a short (~100–150 word) original passage written for this course, embedded in the notebook — avoids any licensing ambiguity and keeps output stable.

### 4. Three doors, one notebook

| Door | How the learner runs it | Pilot status |
|---|---|---|
| **Google Colab** | "Open in Colab" badge in lesson README → notebook opens in browser, press Run | Primary free online path (needs a Google account) |
| **JupyterLite** | Static site later in a no-account browser tab | Only *compatibility* guaranteed now: stdlib-only code, no file I/O, no `input()` |
| **Local** | `pip install -r requirements.txt` (Jupyter), open notebook | Supported and documented |

The Colab badge URL uses the form `https://colab.research.google.com/github/<owner>/<repo>/blob/main/lessons/00-hello-ai/lesson.ipynb`, which requires the repo to be pushed publicly to GitHub. The pilot includes `git init`; the actual push/publication is a user-approved step, and badges use a placeholder owner until the repo URL is known.

### 5. Repository layout

```
README.md                      # course map, core path, coverage map, "Start here" -> lesson 00
GLOSSARY.md                    # course-wide glossary (Term | Plain definition | Introduced in)
requirements.txt               # learner-facing: jupyterlab (to open notebooks locally)
requirements-dev.txt           # maintainer-facing: nbclient, nbformat (validation only)
lessons/00-hello-ai/
  README.md                    # math-free explanation, definitions, theory, badges, expected output
  lesson.ipynb                 # RUN -> SEE -> TWEAK -> NAME IT -> UNDERSTAND
  exercises.ipynb              # >=3 exercises with TODO cells
  solutions.ipynb              # completed solutions, clearly separated from exercises
shared/README.md               # placeholder: future shared helpers live here
scripts/validate.py            # headless notebook + structural validation, one command
```

- **Why `solutions.ipynb` as a separate file:** learners cannot see answers while attempting exercises, and the validator can optionally execute solutions too.
- **Why notebooks are checked in without outputs:** stale outputs in git are misleading; the README and markdown cells state the expected output, and "run it yourself" is the point of the course.

### 6. Lesson README contract (pilot instance of `course-structure`)

Sections in order: title + one-line objective → Colab badges (lesson + exercises) → "What you'll do" → "Run it" (Colab / local) → "You should see" (expected output snippet) → "What just happened" (plain language) → "Concepts & Definitions" (term cards) → "Theory in plain words" (+ "Real vs Toy" note) → "Now try" (link to exercises) → optional "Try it with a real AI" callout. No math; jargon appears only after it is defined.

### 7. Validation design

- `scripts/validate.py` uses `nbclient` + `nbformat` (from `requirements-dev.txt`), discovers `lessons/*/lesson.ipynb` (and `lessons/*/solutions.ipynb` when present), executes each top-to-bottom with a timeout, prints per-notebook pass/fail, exits non-zero on any error.
- `exercises.ipynb` is intentionally not executed by default — its TODO cells are expected to be incomplete.
- Each lesson notebook ends with a cell that asserts its deterministic outputs (the greedy sentence string and the fixed-seed sentence) and prints a success marker. This makes validation catch semantic drift, not only crashes.
- **Structural checks** (same command): every lesson README contains the headings "Concepts & Definitions" and "Theory in plain words"; the root `GLOSSARY.md` exists and is linked from the root README; every `**term**` card in a lesson's "Concepts & Definitions" section has a matching row in `GLOSSARY.md` (case-insensitive). Define-before-use in prose remains a review checklist item, since free text is not reliably machine-checkable.
- Determinism relies on: greedy next-word selection with an explicit tie-break, and a fixed `random.Random(SEED)` for the "adventurous" variant. If a future Python version changes an output, validation fails loudly and the golden string is updated deliberately.

### 8. Notebook authoring constraints for JupyterLite compatibility

- Lesson 00 imports only Python standard library modules (e.g. `random`, `re`).
- No filesystem reads/writes, no network calls, no `input()`, no shell magics (`!pip`) in Lesson 00.
- Notebooks include a standard `kernelspec` metadata block so they open cleanly in Colab, JupyterLite, and local Jupyter.

## Risks / Trade-offs

- **Theory coverage vs "for dummies" overwhelm** → Theory always follows the worked example (Run first), term cards stay one sentence, theory stays one screen, tiny math is optional, and the Real-vs-Toy note keeps honesty without depth creep; deeper material is marked optional.
- **"All definitions and theories" vs the ~15-minute lesson** → The anatomy treats ~15 minutes as the hands-on example; explanations are bounded by the coverage map so scope is finite and each lesson's concepts are enumerated.
- **Glossary drift** → The validator's structural check requires every term card to have a glossary row; define-before-use is checked in review.
- **Colab badge needs a public GitHub repo; the repo is not a git repo yet** → `git init` is an early task; badge URLs are finalized when the user approves creating/pushing the GitHub repo, with a placeholder owner until then and an upload-to-Colab fallback noted in the README while unpublished.
- **No-account path (JupyterLite) is not hosted in this pilot** → Lesson 00 stays stdlib-only so hosting later is drop-in; Colab is the free online door for now.
- **Cross-version determinism of seeded `random` output** → golden assertion is verified by running the validator on the supported Python version(s); any drift is caught and the expected string updated intentionally.
- **Learners running cells out of order or skipping the README** → notebook markdown mirrors the README flow, setup lives in one clearly marked cell, and the README's "Run it" says "Run all cells".
- **Free-tier quotas and terms drift (later parts)** → not relevant to the pilot; Part 3 design will pin providers and verify quota/terms at build time.

## Migration Plan

Greenfield — no migration. Rollback is deleting the added files (or reverting the change).

## Open Questions

- GitHub owner/repo name and whether the repo will be public (needed only at publish time for the Colab badge to resolve).
- Whether `solutions.ipynb` should be linked directly from the exercises notebook or only from the README — decide during authoring.
