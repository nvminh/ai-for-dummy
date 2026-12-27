# lesson-17-bias-privacy-cost Specification

## Purpose

Defines Lesson 17 "Bias, privacy, cost" — where bias comes from, what personal data to keep out of prompts, and how to estimate token cost and compute with everyday arithmetic.

## Requirements

### Requirement: Single learning objective
Lesson 17 SHALL teach exactly one idea: AI systems can inherit bias from data and design, can expose private information, and cost real money and energy — so bias, privacy, and cost are checked before deploying anything. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 17
- **THEN** the "Name It" section states that bias, privacy, and cost must be considered before using or deploying an AI system

### Requirement: Key-free bias, privacy, and cost demos
`lesson.ipynb` SHALL include deterministic, API-key-free exercises: analyzing a small bundled example table where outcomes differ between groups to discuss sources of bias; classifying what can and cannot be shared in a prompt (personal data checklist); and estimating token cost with everyday arithmetic (tokens per request × requests per day × price per million tokens). Any optional API demo MUST skip with a friendly message when the free API key is missing; the core lesson MUST complete without a key, Ollama, or a GPU.

#### Scenario: Example completes with no API key
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom with no API key
- **THEN** the bias analysis, privacy checklist, and cost calculation all complete and the success marker prints

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed inputs
- **THEN** the printed cost estimates and analysis outputs are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN computes the cost estimate and analyzes the bundled bias example; SEE explains what the numbers and table show; TWEAK changes exactly one input (for example requests per day or the group table) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 17 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one input and compares

### Requirement: Definitions coverage for Lesson 17
Lesson 17 SHALL define, in plain language as term cards and in the course glossary, at least the terms: bias, fairness, training-data bias, privacy, personal data (PII), data governance, token cost, and compute. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 17.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 17
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 17

### Requirement: Basic-perspective theory of bias, privacy, and cost
Lesson 17 SHALL explain, using everyday language and everyday arithmetic: where bias comes from (data, labels, objectives, deployment context) and what fairness means in practice; what privacy risks come with sending data to an AI service and how personal data and data governance rules reduce them; how token cost is estimated and why compute has an energy cost; and a "Real vs Toy" note. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands bias, privacy, and cost
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 17
- **THEN** they find plain-language explanations of the sources of bias, privacy and personal-data risks, and how token cost and compute are estimated

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: spot bias in a short scenario, write a privacy checklist for a small app, and estimate the monthly cost of a small app from its token usage — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the fixed cost estimate and analysis results) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic outputs and prints a success marker matching the expected output shown in the README
