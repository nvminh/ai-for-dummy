# lesson-07-pytorch Specification

## Purpose

Defines Lesson 07 "The same network in PyTorch" — rebuild the Lesson 06 network in PyTorch to learn tensors, autograd, `nn.Module`, optimizers, and the anatomy of a training loop.

## Requirements

### Requirement: Single learning objective
Lesson 07 SHALL teach exactly one idea: PyTorch does the same neural-network training as Lesson 06, but tensors, autograd, and optimizers automate the gradient bookkeeping — the learner builds the same network and learns the standard training loop. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 07
- **THEN** the "Name It" section states that PyTorch automates the backpropagation and weight-update steps through autograd and an optimizer, while the training-loop structure stays the same

### Requirement: Same network in PyTorch
`lesson.ipynb` SHALL rebuild the Lesson 06 multilayer perceptron in PyTorch on the same bundled 8×8 digits dataset (no dataset download): an `nn.Module` with a hidden layer, a `DataLoader` with batches, cross-entropy loss, an optimizer, and a training loop over epochs, printing test accuracy. It MUST use fixed seeds, run CPU-only with no API key, and run in Google Colab (PyTorch preinstalled) or locally after installing the declared torch requirements.

#### Scenario: Example trains the same network in PyTorch
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom in Google Colab or locally with torch installed
- **THEN** it trains for the configured epochs and prints a test accuracy above a stated floor (at least 90%) and the success marker, with no API key and no GPU

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seeds
- **THEN** the printed accuracy values are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN trains the PyTorch network; SEE explains the training loop's five steps; TWEAK changes exactly one thing (for example the optimizer, learning rate, or a layer) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 07 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one parameter and compares the result

### Requirement: Definitions coverage for Lesson 07
Lesson 07 SHALL define, in plain language as term cards and in the course glossary, at least the terms: tensor, PyTorch, automatic differentiation (autograd), nn.Module, optimizer, DataLoader, and device (CPU/GPU). Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 07.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 07
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 07

### Requirement: Basic-perspective theory of PyTorch
Lesson 07 SHALL explain, using everyday language: the mapping from Lesson 06's from-scratch code to PyTorch (a tensor is a multi-dimensional array that tracks gradients; autograd computes backpropagation; an optimizer applies the gradient-descent step); the five steps of a training loop (forward, loss, zero gradients, backward, step); and what a device (CPU/GPU) means. It MUST include a "Real vs Toy" note comparing a numpy toy network with a framework, and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands what PyTorch automates
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 07
- **THEN** they find plain-language explanations of tensors, autograd, optimizers, the training loop, and devices, and how they map onto Lesson 06's from-scratch steps

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: swap the optimizer, change the learning rate or add a hidden layer, and inspect a tensor's gradient after a backward pass — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the test accuracy floor with the fixed seeds) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic outputs and prints a success marker matching the expected output shown in the README
