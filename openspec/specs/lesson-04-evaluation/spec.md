# lesson-04-evaluation Specification

## Purpose

Defines Lesson 04 "Why accuracy lies" — an imbalanced classification example shows that a useless model can score ~95% accuracy, then learners learn the confusion matrix, precision, recall, F1, and how to choose a metric.

## Requirements

### Requirement: Single learning objective
Lesson 04 SHALL teach exactly one idea: accuracy alone can mislead when classes are imbalanced — the confusion matrix, precision, recall, and F1 tell you what a model actually gets right. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 04
- **THEN** the "Name It" section states the takeaway that accuracy can hide a useless model on imbalanced data and that precision, recall, and F1 reveal it

### Requirement: Imbalanced evaluation example
`lesson.ipynb` SHALL generate a deterministic imbalanced dataset inside the lesson (no download), evaluate a "always predict the majority class" baseline and a trained classifier on it, and print accuracy alongside the confusion matrix, precision, recall, and F1 computed with scikit-learn. It MUST show the majority-class baseline scoring about 95% accuracy with zero recall for the minority class, use a fixed random seed, and run CPU-only with no API key.

#### Scenario: Example exposes the accuracy trap
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the majority-class baseline's ~95% accuracy with zero minority-class recall, plus the confusion matrix, precision, recall, and F1 for the trained classifier

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** all printed metrics are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN evaluates the baseline and a classifier; SEE explains why 95% accuracy can be worthless; TWEAK changes exactly one thing (for example the decision threshold or which class counts as positive) and compares precision and recall; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 04 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares the metrics

### Requirement: Definitions coverage for Lesson 04
Lesson 04 SHALL define, in plain language as term cards and in the course glossary, at least the terms: accuracy, precision, recall, F1 score, confusion matrix, true positives, true negatives, false positives, false negatives, class imbalance, and classification threshold. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 04.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 04
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 04

### Requirement: Basic-perspective theory of evaluation metrics
Lesson 04 SHALL explain, using everyday language and everyday arithmetic: what accuracy, precision, recall, and F1 mean (for example: precision is how many of the flagged items were right; recall is how many of the truly positive items were caught; F1 balances the two); why accuracy lies on imbalanced data; and how to choose a metric for a situation. It MUST include a "Real vs Toy" note and MUST NOT leave any metric as unexplained magic.

#### Scenario: Learner understands the metrics
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 04
- **THEN** they find plain-language explanations of the confusion matrix, accuracy, precision, recall, and F1, and why accuracy can lie on imbalanced data

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: compute precision, recall, and F1 by hand from a small confusion matrix, pick a threshold to trade precision against recall, and choose the right metric for a spam filter versus a disease screening test — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the baseline and classifier metrics with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic metrics and prints a success marker matching the expected output shown in the README
