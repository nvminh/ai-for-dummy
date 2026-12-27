# lesson-11-prompting-patterns Specification

## Purpose

Defines Lesson 11 "Prompting patterns (zero-shot, few-shot, chain-of-thought)" — turning the browser prompting moves from Lesson 01 into named, repeatable patterns sent from code.

## Requirements

### Requirement: Single learning objective
Lesson 11 SHALL teach exactly one idea: the prompting moves from Lesson 01 are named patterns — zero-shot, few-shot, chain-of-thought, and system/role instructions — and a program can send them and compare results. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 11
- **THEN** the "Name It" section names zero-shot, few-shot, chain-of-thought, and system/role prompting, and how a program applies them

### Requirement: Prompting-pattern comparison from code
`lesson.ipynb` SHALL call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to compare the same small task under zero-shot, few-shot (two examples), chain-of-thought, and system/role-instruction prompts, printing replies side by side. API-dependent cells MUST skip with a friendly setup message when the key is missing, while deterministic local parts (building and asserting the prompt strings/templates) still run and complete.

#### Scenario: Example compares prompting patterns with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the replies for the prompt patterns side by side and the success marker

#### Scenario: Example runs without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the API cells print a friendly message explaining how to set the free key, the local prompt-template assertions still complete, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN sends the pattern comparison; SEE explains what changed between replies; TWEAK changes exactly one thing (for example add or remove an example, or the step-by-step instruction) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 11 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one pattern element and compares

### Requirement: Definitions coverage for Lesson 11
Lesson 11 SHALL define, in plain language as term cards and in the course glossary, at least the terms: zero-shot prompting, few-shot prompting, chain-of-thought prompting, system instruction (role prompt), and prompt template. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 11 (terms already defined in Lesson 01 keep their meanings).

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 11
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 11

### Requirement: Basic-perspective theory of prompting patterns
Lesson 11 SHALL explain, using everyday language: why the patterns work (they are the same next-token steering from Lesson 01, now sent from a program); what examples do (they become part of the pattern the model continues); why step-by-step reasoning gives more tokens to work through; how a system/role instruction steers style and behavior; the limits of each pattern; and a "Real vs Toy" note. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands why the patterns work
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 11
- **THEN** they find plain-language explanations of why zero-shot, few-shot, chain-of-thought, and system/role instructions change the model's output

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: write a few-shot prompt for your own task, compare chain-of-thought on a small reasoning question, and wrap a prompt in a reusable prompt-template function — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent replies.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
