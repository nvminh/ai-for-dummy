## Context

See `proposal.md` — Why. Lessons 00–01 are published and archived; main specs (`course-structure`, `pilot-lesson-hello-ai`, `lesson-01-chat-ai`, `example-validation`) define the lesson standards every new lesson follows (anatomy, five-step flow, term cards + glossary, Theory in plain words + Real vs Toy, define-before-use, success check, one-command validation).

The roadmap's Part 1 lessons are 02 ★ "A machine that learns from examples (first classifier)", 03 ○ "Overfitting: passing the test, failing real life", and 04 ★ "Why accuracy lies (evaluation)". Current `requirements.txt` holds only `jupyterlab`; `requirements-dev.txt` holds only the validator tools.

## Goals / Non-Goals

**Goals:**
- Deliver Lessons 02–04 as full lessons using scikit-learn with bundled or generated data (no runtime downloads).
- Satisfy the Part 1 coverage map from the pilot design: AI vs ML vs deep learning; supervised/unsupervised/reinforcement; data, features, labels; linear/logistic regression, k-NN, decision tree & random forest, naive Bayes, k-means, SVM; loss/error; overfitting & underfitting; train/test split; accuracy, precision, recall, F1, confusion matrix.
- Update `requirements.txt` / `requirements-dev.txt`, `README.md`, `GLOSSARY.md`, and the one `course-structure` requirement the new library use requires.

**Non-Goals:**
- Parts 2–4, JupyterLite hosting, model benchmarking or hyperparameter tuning, and deep math (no calculus or linear algebra required).
- Notebook charts as the primary output — printed tables and numbers are the source of truth for the success check.

## Decisions

### 1. Lesson plan and coverage distribution

| Lesson | Slug | Hands-on example | Concepts & definitions introduced |
|---|---|---|---|
| 02 ★ | `02-first-classifier` | k-NN classifier on bundled iris data; train/test split; predict a held-out flower | supervised / unsupervised / reinforcement learning, features, labels, dataset, training set, test set (train/test split), classifier, algorithm, k-nearest neighbors, linear regression, logistic regression, decision tree, random forest, naive Bayes, k-means clustering, support vector machine (SVM) |
| 03 ○ | `03-overfitting` | accuracy of simple vs complex models (tree depth or k) — training accuracy vs test accuracy gap | overfitting, underfitting, model complexity, training error, test error, generalization, regularization |
| 04 ★ | `04-evaluation` | imbalanced dataset where majority-class guessing scores ~95% accuracy with zero minority recall; confusion matrix, precision, recall, F1 | accuracy, precision, recall, F1 score, confusion matrix, true/false positives/negatives, class imbalance, classification threshold |

### 2. Data and determinism

- **Bundled data only:** Lesson 02 and 03 use `sklearn.datasets.load_iris` (shipped inside scikit-learn — no network). Lesson 04 generates a deterministic imbalanced dataset inside the notebook (`make_classification` / numpy with a fixed seed). Never call `fetch_*` datasets.
- **Fixed seeds** (`random_state=42`) everywhere so printed predictions and metrics are identical across runs; the success-check cells assert those exact values (or accuracy thresholds derived from the verified run).
- **CPU-only, key-free**, no shell magics; outputs are printed text so validation does not depend on matplotlib rendering. Matplotlib is available for optional charts only.

### 3. Runtime and dependencies

- Learner requirements: add `numpy`, `scikit-learn`, `matplotlib` to `requirements.txt` (alongside `jupyterlab`).
- Validation environment: change `requirements-dev.txt` to include `-r requirements.txt` before the validation tools (`nbclient`, `nbformat`, `ipykernel`), so `scripts/validate.py` can execute the new notebooks.
- **Colab:** scikit-learn, numpy, matplotlib are preinstalled → no install cell.
- **Local:** `pip install -r requirements.txt`, then `jupyter lab`.
- **JupyterLite/Pyodide:** numpy and scikit-learn are available in Pyodide; lessons are written without file I/O or shell magics so they stay compatible.
- **Course-structure amendment:** the "Account-free, key-free compatibility for foundational lessons" requirement is MODIFIED to describe these Part 1 rules (bundled libraries and bundled/generated data; Colab preinstalled; local requirements; Pyodide compatibility) and to pre-state the Part 2 PyTorch rules (07–08 run in Colab or local Python; Lesson 08 may download a small pretrained model and dataset) so Part 2 needs no second modification of the same requirement.

### 4. Lesson conventions

- Folder layout and README contract follow the established pattern: `README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`; Colab badges; "You should see" reproduces the verified run output; notebooks checked in with no stored outputs and standard kernel metadata.
- Theory sections cover each listed model family in one plain-language paragraph with an everyday analogy; Lesson 02's "Real vs Toy" contrasts a hand-written rule with a learned classifier; Lessons 03–04 compare the small teaching datasets with real data.
- The root `README.md` course map marks 02–04 **published** with links; every new term card gets an alphabetical row in `GLOSSARY.md` linking to its lesson.

## Risks / Trade-offs

- **scikit-learn version drift changes exact numbers** → fixed seeds and simple models keep numbers stable; the validator executes the notebooks, and any drift fails loudly and updates the expected values and README together.
- **Dev environment must install the learner libraries** → `requirements-dev.txt` includes `-r requirements.txt`; `requirements.txt` remains the single learner source of truth.
- **Beginners may read the model-family tour as "memorize eight models"** → each family gets one plain paragraph and one analogy; only k-NN is built hands-on in Lesson 02, and the tour is explicitly labelled as a map.
- **Sklearn import time / first-run overhead in JupyterLite** → lessons use small data and no plots as assertions; acceptable.
- **Imbalanced synthetic data looks artificial** → Lesson 04 explains why the synthetic setup represents real imbalanced problems (fraud, disease screening).

## Migration Plan

Greenfield addition. Rollback: delete the three lesson folders, revert the `README.md`, `GLOSSARY.md`, `requirements*.txt`, and `course-structure` changes.

## Open Questions

- Exact default `k`, tree depths, and synthetic dataset parameters — chosen during authoring and recorded in the "You should see" outputs.
