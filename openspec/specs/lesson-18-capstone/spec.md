# lesson-18-capstone Specification

## Purpose

Defines Lesson 18 "Capstone: build and share" — combine prompting, retrieval, citations, verification, and safety into a small working application ("chat with your own notes") with a simple UI, using the free API key rules from Part 3.

## Requirements

### Requirement: Single learning objective
Lesson 18 SHALL teach exactly one idea: a useful AI application is a few proven pieces wired together — prompt, retrieval, citations, verification, and guardrails — and building a small prototype shows what production would still need. The lesson MUST state this takeaway in plain language in a "Name It" section.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 18
- **THEN** the "Name It" section states the takeaway that an application combines prompting, retrieval, citations, and verification, and that a prototype differs from production

### Requirement: "Chat with your own notes" app
`lesson.ipynb` SHALL build a small "chat with your own notes" application: accept notes (the bundled sample notes or the learner's own pasted text), chunk them, retrieve relevant chunks for a question, call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to answer with citations to the retrieved chunks, and present a simple UI with Gradio (one documented Colab bootstrap line allowed). Retrieval MUST work without an API key, API-dependent cells MUST skip with a friendly message when the key is missing, and the lesson MUST NOT require paid hosting; any share link is optional and temporary.

#### Scenario: App answers from notes with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** the app retrieves relevant note chunks, answers with citations to them, and the success marker prints

#### Scenario: App builds without a key or paid services
- **WHEN** a learner runs `lesson.ipynb` without an API key and does not share the app
- **THEN** the chunking and retrieval checks complete locally, API cells print a friendly message explaining how to set the free key, no paid service is required, and the success marker prints

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN builds and runs the app; SEE explains the grounded answer and its citations; TWEAK changes exactly one thing (notes, chunk size, or top-k) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 18 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares

### Requirement: Definitions coverage for Lesson 18
Lesson 18 SHALL define, in plain language as term cards and in the course glossary, at least the terms: application, user interface (UI), prototype, deployment, and responsible AI checklist. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 18 (terms defined earlier, such as RAG, citation, and grounding, keep their meanings).

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 18
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 18

### Requirement: Basic-perspective theory from prototype to production
Lesson 18 SHALL explain, using everyday language: how the pieces fit together (prompt, retrieval, citations, verification, guardrails); the difference between a prototype and production (security, evaluation, monitoring, cost, privacy); and a responsible-AI checklist. It MUST include a "Real vs Toy" note and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands prototype versus production
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 18
- **THEN** they find plain-language explanations of how the pieces combine and what production adds beyond a prototype

### Requirement: Capstone checklist with model solution
`exercises.ipynb` SHALL provide a capstone completion checklist of at least six observable items (for example: notes loaded, chunks retrieved, answer with citations, verification step included, privacy reminder shown, someone else can try it) and `solutions.ipynb` MUST contain a complete reference version of the app and notes on what to look for.

#### Scenario: Learner completes and checks the capstone
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find a checklist of at least six observable items and a clearly separated `solutions.ipynb` reference app

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and a success checklist, print a success marker, and `README.md` SHALL reproduce the expected output and checklist.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
