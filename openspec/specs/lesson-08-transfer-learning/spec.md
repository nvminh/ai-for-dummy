# lesson-08-transfer-learning Specification

## Purpose

Defines Lesson 08 "Transfer learning: a giant model in 10 lines" — reuse a small pretrained image model, freeze its learned features, and train a new head on a small image task, while learning CNNs, feature extraction, and fine-tuning.

## Requirements

### Requirement: Single learning objective
Lesson 08 SHALL teach exactly one idea: a pretrained model already knows useful general features, so transfer learning reuses them to learn a new task from a few examples. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 08
- **THEN** the "Name It" section states that transfer learning keeps the features a pretrained model already learned and trains only a small new part for the new task

### Requirement: Pretrained-model transfer example
`lesson.ipynb` SHALL load a small pretrained image model with torchvision (downloading its public weights — the one allowed runtime download), freeze its feature layers, replace the final classification head, and train that head on a small image dataset subset (also downloaded) with a held-out test split; it SHALL print test accuracy. It MUST use fixed seeds, run CPU-only with no API key, complete in Google Colab (torch/torchvision preinstalled) or locally with the declared requirements, and note in the README that the first run needs internet and roughly how large the downloads are.

#### Scenario: Example trains a new head on pretrained features
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom with internet access for the model and dataset download
- **THEN** it trains the new head and prints a test accuracy above a stated floor plus a success marker, with no API key and no GPU

#### Scenario: Example is deterministic with fixed seeds
- **WHEN** the notebook is run twice with the same fixed seeds
- **THEN** the printed accuracy values are identical (within the stated tolerance for the torch version)

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN trains the new head on frozen features; SEE explains accuracy with only a few examples; TWEAK changes exactly one thing (for example unfreezing more layers or training longer) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 08 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares the result

### Requirement: Definitions coverage for Lesson 08
Lesson 08 SHALL define, in plain language as term cards and in the course glossary, at least the terms: convolutional neural network (CNN), convolution, filter (kernel), pooling, pretrained model, transfer learning, feature extraction, fine-tuning, and frozen layers. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 08.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 08
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 08

### Requirement: Basic-perspective theory of CNNs and transfer learning
Lesson 08 SHALL explain, using everyday language: how convolution works (a small filter slides over the image looking for a pattern); how stacking layers builds simple-to-complex features; what a pretrained model already knows; the difference between feature extraction (freezing the base) and fine-tuning (updating some base layers too); and why a few examples suffice. It MUST include a "Real vs Toy" note comparing Lessons 06–07's small networks on digits with real image models trained on millions of images, and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands CNNs and transfer learning
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 08
- **THEN** they find plain-language explanations of convolution, pooling, pretrained models, feature extraction, fine-tuning, and why small data can work

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: unfreeze more layers and compare, compare with a randomly initialized head only, and try a different learning rate or more epochs — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with a machine-checkable assertion on its expected behavior (the test accuracy floor with the fixed seeds) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the expected accuracy floor and prints a success marker matching the expected output shown in the README
