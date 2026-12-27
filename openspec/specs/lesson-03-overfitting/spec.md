# lesson-03-overfitting Specification

## Purpose

Defines Lesson 03 "Overfitting: passing the test, failing real life" — learners watch a model memorize training examples and do worse on unseen examples, and learn overfitting, underfitting, model complexity, generalization, and regularization in plain words.

## Requirements

### Requirement: Single learning objective
Lesson 03 SHALL teach exactly one idea: a model that memorizes its examples can score perfectly on them and still fail on new ones — the goal is to generalize to unseen examples. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 03
- **THEN** the "Name It" section states the takeaway that a model that memorizes its training examples can fail on new examples, so the goal is generalizing

### Requirement: Complexity and accuracy-gap experiment
`lesson.ipynb` SHALL train models of increasing complexity on the same bundled iris dataset (for example a decision tree with growing depth, or k-nearest neighbors with k from 15 down to 1), and print training accuracy and test accuracy side by side so the gap is visible. It MUST use a fixed random seed, run CPU-only with no API key and no dataset download, and complete quickly in Google Colab and locally.

#### Scenario: Example shows the train/test gap
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints training and test accuracy for each complexity setting, showing training accuracy reaching 100% while test accuracy drops for the most complex setting

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** all printed accuracies are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN compares simple and complex models; SEE explains the gap between training and test accuracy; TWEAK changes exactly one thing (the complexity setting, such as tree depth or `k`) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 03 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one complexity setting and compares the output

### Requirement: Definitions coverage for Lesson 03
Lesson 03 SHALL define, in plain language as term cards and in the course glossary, at least the terms: overfitting, underfitting, model complexity, training error, test error, generalization, and regularization. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 03.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 03
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 03

### Requirement: Basic-perspective theory of overfitting
Lesson 03 SHALL explain, using everyday language and at most everyday arithmetic: why memorizing examples differs from learning the pattern; how model complexity controls the risk of overfitting; why good training accuracy is not enough; what regularization does in plain words (it penalizes memorizing); and a "Real vs Toy" note about the tiny iris dataset and what real practice adds (validation sets or cross-validation, more data, regularization). It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands overfitting
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 03
- **THEN** they find plain-language explanations of underfitting, overfitting, the complexity dial, training vs test error, and regularization

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: find the complexity setting with the best test accuracy, make a model underfit on purpose, and write down the rule the most complex tree learned — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the printed accuracy table with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic accuracy outputs and prints a success marker matching the expected output shown in the README
