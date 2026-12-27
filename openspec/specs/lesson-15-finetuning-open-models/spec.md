# lesson-15-finetuning-open-models Specification

## Purpose

Defines Lesson 15 "When to fine-tune / run open models (Ollama)" — decide when fine-tuning is worth it compared with prompting or RAG, and run an open-weights model locally with Ollama.

## Requirements

### Requirement: Single learning objective
Lesson 15 SHALL teach exactly one idea: most needs are met by prompting or RAG first, fine-tuning is for changing a model's behavior or style at scale, and open-weights models can be run locally. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 15
- **THEN** the "Name It" section states the decision order (prompt → RAG → fine-tune) and that open-weights models can run locally through tools like Ollama

### Requirement: Decision guide and local Ollama example
`lesson.ipynb` SHALL include a deterministic decision guide (checklist/table for choosing prompt, RAG, or fine-tuning for a scenario) and a hands-on local Ollama section: install Ollama locally, pull a small open model, and send the same prompt to it and (when the free API key is set) to the free-tier API for comparison. Decision-guide parts MUST run without an API key or Ollama; the Ollama cells MUST skip with a friendly setup message when Ollama is not installed or running, and API cells MUST skip with a friendly message when the key is missing, while deterministic local assertions still run.

#### Scenario: Example runs without Ollama or a key
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom with neither Ollama nor an API key
- **THEN** the decision-guide checks complete, the Ollama/API cells print friendly setup messages, and the notebook prints the success marker

#### Scenario: Example runs with Ollama
- **WHEN** a learner has installed Ollama locally with a small model pulled and runs `lesson.ipynb`
- **THEN** it prints the local model's reply and the README explains the local install requirement and model download

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN applies the decision guide and runs the local model; SEE explains the local reply and how it compares; TWEAK changes exactly one thing (for example the model, temperature, or the scenario) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 15 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares

### Requirement: Definitions coverage for Lesson 15
Lesson 15 SHALL define, in plain language as term cards and in the course glossary, at least the terms: fine-tuning, LoRA, quantization, open-weights model, closed model, and local model runtime (Ollama). Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 15.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 15
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 15

### Requirement: Basic-perspective theory of fine-tuning and open models
Lesson 15 SHALL explain, using everyday language: when fine-tuning helps and when prompting or RAG is better; what fine-tuning changes (the model's parameters, adjusting behavior/style rather than adding facts); LoRA (training small adapter layers instead of the whole model); quantization (fewer bits per weight = smaller and faster with a small quality cost); and hosted versus local open-weights models. It MUST include a "Real vs Toy" note and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands fine-tuning and local models
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 15
- **THEN** they find plain-language explanations of fine-tuning, LoRA, quantization, open-weights versus closed models, and running a model locally

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: apply the decision guide to three scenarios, try the local model with a different temperature or model, and compare the same prompt on the free API versus the local model — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent replies.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
