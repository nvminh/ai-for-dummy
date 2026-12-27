# lesson-14-agent Specification

## Purpose

Defines Lesson 14 "A tiny agent" — an agent loop where an LLM chooses tools, observes results, and continues until it can answer, with guardrails that keep it bounded.

## Requirements

### Requirement: Single learning objective
Lesson 14 SHALL teach exactly one idea: an agent is a loop — the LLM chooses a tool, the program runs it, the result goes back into the context, and the model continues until it can answer — and guardrails bound the loop. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 14
- **THEN** the "Name It" section states that an agent loops through choose-tool → run-tool → observe until the model gives a final answer, with a step limit as a guardrail

### Requirement: Tiny agent example
`lesson.ipynb` SHALL call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to run a tiny agent with two or three local Python tools (for example a calculator, a lookup in a bundled dictionary, and a word counter), printing each step (tool chosen, arguments, observation) and the final answer, and stopping at a maximum number of steps (a guardrail). API-dependent cells MUST skip with a friendly setup message when the key is missing, while deterministic local parts (running each tool directly) still run and complete.

#### Scenario: Example runs the agent loop with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints at least one tool step and the final answer, respects the step limit, and prints the success marker

#### Scenario: Example runs without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the API cells print a friendly message explaining how to set the free key, the local tool checks still complete, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN runs the agent; SEE explains each loop step; TWEAK changes exactly one thing (for example add a tool or lower the step limit) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 14 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one thing and compares

### Requirement: Definitions coverage for Lesson 14
Lesson 14 SHALL define, in plain language as term cards and in the course glossary, at least the terms: agent, tool, agent loop (plan–act–observe), guardrail, and step limit. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 14.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 14
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 14

### Requirement: Basic-perspective theory of agents
Lesson 14 SHALL explain, using everyday language: the agent loop step by step; why loops can go wrong (endless loops, choosing the wrong tool, invented arguments, runaway cost) and what guardrails do (step limits, allowed tools, validation); and a "Real vs Toy" note comparing the toy agent with real agent products. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands agent loops and guardrails
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 14
- **THEN** they find plain-language explanations of the agent loop, tools, and why guardrails matter

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: add a new tool, lower the maximum steps and observe the change, and ask a question that needs two tools in a row — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent steps.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
