# lesson-05-neuron-by-hand Specification

## Purpose

Defines Lesson 05 "A neuron by hand" — how one artificial neuron computes (weights, bias, activation) and how adjusting its weights lets it learn, plus the XOR limit that motivates neural networks.

## Requirements

### Requirement: Single learning objective
Lesson 05 SHALL teach exactly one idea: an artificial neuron multiplies its inputs by weights, adds a bias, and applies an activation function — and adjusting those weights from examples is how it learns. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 05
- **THEN** the "Name It" section states that a neuron computes a weighted sum plus bias passed through an activation function, and that adjusting weights is how it learns

### Requirement: Neuron implemented from scratch
`lesson.ipynb` SHALL implement a single neuron from scratch using only numpy: the learner sets weights by hand to compute AND and OR with a step activation, sees that one neuron cannot solve XOR, and runs a small weight-adjusting learning loop that learns AND from examples. It MUST use a fixed random seed, run CPU-only, need no API key and no dataset download, and run in Google Colab, locally, and in JupyterLite/Pyodide (numpy is available there).

#### Scenario: Example demonstrates a neuron and its limit
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the AND and OR outputs for the hand-set weights, shows XOR cannot be solved by one neuron (or matches the stated XOR output), and prints weights learned from the example loop

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** all printed outputs and learned weights are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN builds and runs the neuron; SEE explains what the weighted sum, bias, and activation did; TWEAK changes exactly one thing (one weight, the bias, or the learning rate) and compares the output; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 05 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one parameter and compares the output

### Requirement: Definitions coverage for Lesson 05
Lesson 05 SHALL define, in plain language as term cards and in the course glossary, at least the terms: artificial neuron (perceptron), weight, bias, activation function, step function, sigmoid, ReLU, loss, learning rate, parameters, and hyperparameters. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 05.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 05
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 05

### Requirement: Basic-perspective theory of a neuron
Lesson 05 SHALL explain, using everyday language and at most everyday arithmetic: a weighted sum as "how much each input matters"; a bias as shifting the threshold; an activation function as adding a bend; why a single neuron cannot solve XOR (one straight line cannot separate the classes); loss as a measure of how wrong the neuron is; and learning as nudging weights to lower the loss. It MUST include a "Real vs Toy" note comparing one hand-built neuron with millions of neurons in real networks, and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands the neuron
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 05
- **THEN** they find plain-language explanations of the weighted sum, bias, activation, the XOR limit, loss, learning by adjusting weights, and how one neuron differs from real networks

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: set weights and bias by hand for AND/OR, try different learning rates in the learning loop, and combine two neurons to solve XOR — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (AND/OR results and the learned weights with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic outputs and prints a success marker matching the expected output shown in the README
