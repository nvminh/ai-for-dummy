# lesson-06-nn-from-scratch Specification

## Purpose

Defines Lesson 06 "A neural network from scratch (digits)" — build and train a small multilayer perceptron in numpy on bundled 8×8 digit images, learning loss, gradient descent, backpropagation, epochs, batches, learning rate, regularization, and dropout.

## Requirements

### Requirement: Single learning objective
Lesson 06 SHALL teach exactly one idea: a neural network is layers of neurons, and training it means reducing a loss by adjusting all the weights with gradient descent, where backpropagation computes how much each weight contributed to the error. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 06
- **THEN** the "Name It" section states that training a network reduces its loss by adjusting weights with gradient descent, using backpropagation to find each weight's share of the error

### Requirement: Neural network trained from scratch
`lesson.ipynb` SHALL load the bundled 8×8 digits dataset shipped with scikit-learn (no download); implement a two-layer multilayer perceptron in numpy (input 64 → hidden layer → 10 outputs, ReLU/softmax activations, cross-entropy loss, mini-batch gradient descent with backpropagation); train it on a train split; and print test accuracy. It MUST use a fixed random seed, complete in under about one minute on a CPU, need no API key and no GPU, and run in Google Colab, locally, and in JupyterLite/Pyodide.

#### Scenario: Example trains a working network
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints a test accuracy above a stated floor (at least 90%) and the success marker, with no download, no API key, and no GPU

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** the printed loss and accuracy values are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN trains the network; SEE explains what the loss and accuracy mean; TWEAK changes exactly one hyperparameter (for example hidden layer size, learning rate, or epochs) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 06 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one hyperparameter and compares the result

### Requirement: Definitions coverage for Lesson 06
Lesson 06 SHALL define, in plain language as term cards and in the course glossary, at least the terms: neural network, multilayer perceptron (MLP), layer, hidden layer, forward pass, loss function, cross-entropy, gradient descent, backpropagation, epoch, batch, learning rate, regularization, dropout, and hyperparameter. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 06.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 06
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 06

### Requirement: Basic-perspective theory of neural network training
Lesson 06 SHALL explain, using everyday language and at most everyday arithmetic: the forward pass step by step; loss as a measure of how wrong the output is; backpropagation as working backwards to see how much each weight contributed (intuition only — no calculus required); gradient descent as walking downhill on the loss; epochs and batches; the learning rate (too small = slow, too big = unstable); and how regularization and dropout discourage memorizing. It MUST include a "Real vs Toy" note and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands backpropagation and gradient descent
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 06
- **THEN** they find plain-language explanations of the forward pass, loss, backpropagation, gradient descent, epochs and batches, learning rate, regularization, and dropout

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: change the hidden layer size, try a too-large and a too-small learning rate, and add dropout or regularization and compare — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the test accuracy floor and the printed success marker with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic outputs and prints a success marker matching the expected output shown in the README
