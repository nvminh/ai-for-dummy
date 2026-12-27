## Why

Lessons 00–01 cover what a language model is and how to prompt one. Part 1 (Classical ML) delivers the next roadmap step — three lessons: **02 "A machine that learns from examples"** (★), **03 "Overfitting: passing the test, failing real life"** (○), and **04 "Why accuracy lies"** (★) — that give learners the core intuition of learning from data before neural networks. These lessons use scikit-learn with bundled datasets, so the `course-structure` runtime requirement needs one clarification.

## What Changes

- Add **Lesson 02 — A machine that learns from examples** (first classifier): train a k-nearest-neighbors classifier on the bundled iris flowers, split into training and test examples, and meet the classical model families (linear/logistic regression, k-NN, decision tree & random forest, naive Bayes, k-means, SVM) in plain words.
- Add **Lesson 03 — Overfitting: passing the test, failing real life**: watch training accuracy and test accuracy diverge as model complexity rises (tree depth, k), learn overfitting/underfitting, generalization, and regularization.
- Add **Lesson 04 — Why accuracy lies**: an imbalanced dataset where "always predict the majority" scores ~95% accuracy and is useless; learn confusion matrix, precision, recall, F1, and how to pick a metric.
- Update root `README.md` (mark 02–04 published with links, update Part 1 coverage if needed), add all new terms to `GLOSSARY.md`, and update `requirements.txt` (`numpy`, `scikit-learn`, `matplotlib`) and `requirements-dev.txt` so the validator environment has the lesson libraries.
- Modify `course-structure` → "Account-free, key-free compatibility for foundational lessons": Part 1 lessons may use bundled libraries (scikit-learn) with bundled or generated data — no API keys, no GPU, no dataset downloads at runtime — and the requirement text is updated to cover the Part 1 and PyTorch runtime rules.

## Capabilities

### New Capabilities
- `lesson-02-first-classifier`: Lesson 02 — single objective, runnable k-NN classifier on bundled iris data, five-step flow, definitions coverage (supervised/unsupervised/reinforcement learning, features, labels, train/test split, classifier, k-NN and the classical model families), basic-perspective theory, exercises with solutions, observable success check.
- `lesson-03-overfitting`: Lesson 03 — single objective, runnable complexity-vs-accuracy experiment, five-step flow, definitions (overfitting, underfitting, model complexity, training/test error, generalization, regularization), basic-perspective theory, exercises, success check.
- `lesson-04-evaluation`: Lesson 04 — single objective, runnable imbalanced-dataset evaluation, five-step flow, definitions (accuracy, precision, recall, F1, confusion matrix, class imbalance), basic-perspective theory, exercises, success check.

### Modified Capabilities
- `course-structure`: "Account-free, key-free compatibility for foundational lessons" is modified to define the library/bundled-data rules for Part 1 (scikit-learn allowed; Colab preinstalled, local via requirements, JupyterLite/Pyodide where libraries exist) and the PyTorch lesson rules (lessons 07–08 run in Colab or local Python; Lesson 08 may download a small pretrained model and dataset).

## Impact

- New files: `lessons/02-first-classifier/`, `lessons/03-overfitting/`, `lessons/04-evaluation/` — each with `README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`.
- Updated files: `README.md` (course map), `GLOSSARY.md` (new terms), `requirements.txt` (learner libraries), `requirements-dev.txt` (validation includes learner libraries).
- New learner dependencies: `numpy`, `scikit-learn`, `matplotlib`. No API keys, no GPU, no runtime dataset downloads. Other main specs (`pilot-lesson-hello-ai`, `lesson-01-chat-ai`, `example-validation`) unchanged.
