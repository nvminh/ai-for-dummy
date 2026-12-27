# lesson-10-next-token Specification

## Purpose

Defines Lesson 10 "How an LLM predicts the next token" — the bridge from Lesson 00's toy predictor to real LLMs: tokenization, token embeddings, positional encoding, self-attention, transformers, pre-training, sampling, and alignment.

## Requirements

### Requirement: Single learning objective
Lesson 10 SHALL teach exactly one idea: a real LLM predicts one token at a time from its whole context — text becomes tokens, tokens become vectors with position information, transformer attention layers weigh how much each token matters, then the model samples the next token. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 10
- **THEN** the "Name It" section states the takeaway that an LLM turns text into tokens, understands them through attention layers, and samples the next token one step at a time

### Requirement: Tokenization demo and temperature comparison
`lesson.ipynb` SHALL include a deterministic, key-free tokenization demonstration on fixed text, and — when the free API key is set — call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to compare the same prompt at low temperature versus high temperature. API-dependent cells MUST skip with a friendly setup message when the key is missing, while the deterministic local assertions still run and complete.

#### Scenario: Example runs with the free API key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the tokenization results and two replies to the same prompt at different temperatures plus the success marker

#### Scenario: Example runs without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the API cells print a friendly message explaining how to set the free key, the tokenization demonstration and its assertions still complete, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN runs the tokenization demo and the temperature comparison; SEE explains what tokens and sampling variation show; TWEAK changes exactly one thing (for example the temperature, top-p, or a prompt word) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 10 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one setting and compares the output

### Requirement: Definitions coverage for Lesson 10
Lesson 10 SHALL define, in plain language as term cards and in the course glossary, at least the terms: tokenization, token embedding, positional encoding, self-attention, transformer, pre-training, sampling (temperature, top-k, top-p), and alignment (RLHF/DPO). Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 10 (terms already defined in Lesson 00/01 keep their meanings).

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 10
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 10

### Requirement: Basic-perspective theory of the transformer LLM
Lesson 10 SHALL explain, using everyday language and at most everyday arithmetic: the step-by-step pipeline from text to next-token probabilities (text → tokens → embeddings → position information → attention layers → next-token scores → sampling); how self-attention lets each token look at other tokens and weigh their relevance (a plain-language query/key/value intuition); pre-training as next-token prediction on huge text; how sampling controls (temperature, top-k, top-p) change the pick; what alignment (RLHF/DPO) adds; and a "Real vs Toy" note comparing Lesson 00's toy predictor with a real transformer LLM. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands how an LLM produces the next token
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 10
- **THEN** they find plain-language explanations of tokenization, embeddings, positional encoding, self-attention, transformers, pre-training, sampling, alignment, and how they differ from the Lesson 00 toy

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: find a surprising tokenization, compare the same prompt at temperature 0 and high temperature, and count tokens for two texts — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent replies.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
