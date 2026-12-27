# lesson-12-structured-output Specification

## Purpose

Defines Lesson 12 "Structured output & function calling" — get reliable machine-readable JSON from an LLM, validate it, and let the model request Python functions to call.

## Requirements

### Requirement: Single learning objective
Lesson 12 SHALL teach exactly one idea: an LLM can return structured, machine-readable output (JSON) and ask to call functions (tools), but the program still parses, validates, and executes them. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 12
- **THEN** the "Name It" section states that structured output lets programs use model answers as data and that function calling lets the model choose a tool the program runs

### Requirement: Structured output and function-calling example
`lesson.ipynb` SHALL call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to (a) ask the model to extract named fields from a short text as a JSON object matching a stated schema, parse it with Python's `json` module, and validate required keys and types; and (b) define two local Python tools with JSON schemas and run a small function-calling loop where the model picks a tool and arguments, the program runs the tool, and returns the result. API-dependent cells MUST skip with a friendly setup message when the key is missing, while deterministic local parts (parsing and validating bundled JSON samples) still run and complete.

#### Scenario: Example with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the validated JSON fields and the function-calling steps for the chosen tool plus the success marker

#### Scenario: Example runs without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the API cells print a friendly message explaining how to set the free key, the local parsing/validation checks still complete, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN extracts JSON; SEE explains the parsed fields and the tool call; TWEAK changes exactly one thing (for example the schema or a tool) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 12 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares

### Requirement: Definitions coverage for Lesson 12
Lesson 12 SHALL define, in plain language as term cards and in the course glossary, at least the terms: structured output, JSON, JSON schema, parsing, validation, function calling (tool calling), and tool. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 12.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 12
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 12

### Requirement: Basic-perspective theory of structured output and tools
Lesson 12 SHALL explain, using everyday language: how asking for a schema shapes the model's text so it can be parsed as JSON; why a program must still validate the result; how function calling works step by step (the model emits a tool name and JSON arguments, the program runs the tool, returns the result, and the model continues); and a "Real vs Toy" note. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands structured output and function calling
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 12
- **THEN** they find plain-language explanations of JSON schemas, validation, and the function-calling loop

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: validate a deliberately broken JSON response, add a third tool with its schema, and extract a different set of fields with a new schema — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent replies.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
