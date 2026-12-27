# lesson-02-first-classifier Specification

## Purpose

Defines Lesson 02 "A machine that learns from examples" — the first classifier: a model learns a rule from labeled examples (iris flowers) instead of hand-written rules, and the classical model families are introduced in plain words.

## Requirements

### Requirement: Single learning objective
Lesson 02 SHALL teach exactly one idea: machine learning learns a rule from labeled examples (data with features and labels) instead of hand-written rules, so the learner trains a first classifier and makes a prediction from it. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 02
- **THEN** the "Name It" section states that a classifier learns patterns from labeled examples instead of following hand-written rules

### Requirement: First classifier example
`lesson.ipynb` SHALL load the bundled iris dataset shipped with scikit-learn (no download), split the examples into a training set and a test set, train a k-nearest-neighbors classifier, predict a held-out flower, and print the test accuracy. It MUST use a fixed random seed for determinism, run CPU-only with no API key, and complete in Google Colab and locally after installing the course requirements.

#### Scenario: Example trains and predicts
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints a prediction for a held-out flower and a test accuracy number, with no download, no API key, and no GPU

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** the printed prediction and accuracy are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN trains and predicts; SEE explains what the prediction and accuracy mean; TWEAK changes exactly one thing (for example `k` or the train/test split) and compares the result; NAME IT states the plain-language takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 02 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one parameter and compares the output

### Requirement: Definitions coverage for Lesson 02
Lesson 02 SHALL define, in plain language as term cards and in the course glossary, at least the terms: supervised learning, unsupervised learning, reinforcement learning, features, labels, dataset, training set, test set (train/test split), classifier, algorithm, k-nearest neighbors, linear regression, logistic regression, decision tree, random forest, naive Bayes, k-means clustering, and support vector machine (SVM). Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 02.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 02
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 02

### Requirement: Basic-perspective theory of classical machine learning
Lesson 02 SHALL explain, using everyday language and at most everyday arithmetic: the difference between AI, machine learning, and deep learning; how a classifier learns from examples; k-nearest neighbors step by step (find the k most similar examples, let them vote); and a one-paragraph plain-language explanation of how each classical model family works (linear regression, logistic regression, decision tree and random forest, naive Bayes, k-means clustering, SVM). It MUST include a "Real vs Toy" note comparing a hand-written rule with a learned classifier and naming what real machine-learning practice adds, and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands how a classifier learns
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 02
- **THEN** they find plain-language explanations of supervised learning, the k-NN voting idea, each classical model family, and how a learned classifier differs from a hand-written rule

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: change `k` and compare accuracy, predict a new made-up flower, and swap in another model family (such as a decision tree) and compare — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the prediction and test accuracy with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic prediction and accuracy and prints a success marker matching the expected output shown in the README
