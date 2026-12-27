# lesson-16-hallucination Specification

## Purpose

Defines Lesson 16 "Hallucination & how to verify" — why language models produce plausible but false text, and how to verify claims with sources, citations, grounded answers, and repeatable evaluations.

## Requirements

### Requirement: Single learning objective
Lesson 16 SHALL teach exactly one idea: an LLM predicts plausible text, not verified truth, so you verify claims against trusted sources and build checks (grounding, citations, evals) into your workflow. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 16
- **THEN** the "Name It" section states that a model produces plausible text rather than checked truth, so claims must be verified against trusted sources

### Requirement: Fact-checking example against bundled sources
`lesson.ipynb` SHALL call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) with a fixed set of factual questions, extract the claims, and check them against a bundled list of source facts included with the lesson, printing how many claims were supported, wrong, or unverifiable. API-dependent cells MUST skip with a friendly setup message when the key is missing, while deterministic local parts (the source list, the verification checklist, and a bundled example scoring) still run and complete.

#### Scenario: Example fact-checks model claims with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the claims, which ones matched the bundled sources, and the success marker

#### Scenario: Example runs without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the API cells print a friendly message explaining how to set the free key, the local verification checks still complete, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN gathers claims and checks them; SEE explains which claims were supported and why others were not; TWEAK changes exactly one thing (for example the source list or a question, or grounds the prompt with the sources) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 16 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares

### Requirement: Definitions coverage for Lesson 16
Lesson 16 SHALL define, in plain language as term cards and in the course glossary, at least the terms: verification, evaluation (evals), benchmark, and knowledge cutoff. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 16 (terms already defined earlier, such as hallucination, grounding, and citation, keep their meanings).

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 16
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 16

### Requirement: Basic-perspective theory of hallucination and verification
Lesson 16 SHALL explain, using everyday language: why hallucination happens (the model predicts plausible text, not checked truth; limited or outdated knowledge; no lookup unless sources are given); how grounding with sources and citations helps; how a repeatable verification process works (pick trusted sources, ask for citations, cross-check, keep a small test set of questions = evals, compare against benchmarks); and a "Real vs Toy" note. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands hallucination and verification
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 16
- **THEN** they find plain-language explanations of why hallucination happens, how grounding and citations help, and how evals and benchmarks fit into verification

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: write a verification checklist for a topic you know well, catch a made-up citation, and write three test questions to evaluate a model's answer — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent claims.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
