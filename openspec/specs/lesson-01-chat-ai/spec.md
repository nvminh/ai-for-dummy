# lesson-01-chat-ai Specification

## Purpose

Defines Lesson 01 "Using a chat AI well" — a browser-only, no-code lesson that teaches complete beginners how to steer a chat AI with a clear prompt, examples, step-by-step requests, iteration, and verification, and the basic-perspective theory of why that works.

## Requirements

### Requirement: Single learning objective
Lesson 01 SHALL teach exactly one idea: a chat AI continues the conversation one token at a time, so a clear prompt (task, context, format), examples, step-by-step requests, and iteration steer it toward better answers. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 01
- **THEN** the "Name It" section states the single takeaway that a chat AI keeps predicting what comes next and that your prompt shapes those predictions

### Requirement: Browser-only, no-code path
Lesson 01 SHALL be completable entirely through the web interface of any free chat AI in a browser, with no code written or executed by the learner, no API key, no software install, and no paid account. The lesson README MUST list at least two free chat AI options the learner can use, MUST note that free tiers may require a free account, and MUST NOT depend on any single provider's interface.

#### Scenario: Learner completes the lesson with a browser and a free chat AI
- **WHEN** a learner follows Lesson 01 using a listed free chat AI
- **THEN** no code is written or executed, no API key is needed, nothing is installed, and no paid account is required

#### Scenario: Provider-independent instructions
- **WHEN** a learner uses a different free chat AI than the ones the lesson names
- **THEN** every instruction still applies (for example, "send this prompt in the chat box") and the learner can complete the lesson

### Requirement: Five-step example-first flow
Lesson 01 SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN sends a vague demo prompt to the learner's chat AI; SEE explains what to notice about the generic reply; TWEAK has the learner change exactly one thing — replacing the prompt with a specific one that adds a task, context or audience, and a format — then compare the two replies; NAME IT states the plain-language takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 01 README and `lesson.ipynb` are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak section asks the learner to change exactly one thing (the prompt) and compare the two replies

### Requirement: Definitions coverage for Lesson 01
Lesson 01 SHALL define, in plain language as term cards and in the course glossary, at least the terms: chat AI (AI assistant), prompt, prompt engineering, context window, few-shot examples, chain-of-thought, temperature, and hallucination. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 01.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 01
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 01

### Requirement: Basic-perspective theory of prompting
Lesson 01 SHALL explain, using everyday language and at most everyday arithmetic, how prompting works: a chat AI is Lesson 00's next-token predictor grown up; it re-reads the prompt and conversation within its context window and predicts tokens one at a time; instructions and examples shape which continuations are likely; step-by-step requests give it more tokens to work through before answering; temperature controls how random its next-token choices are; iteration adds to the context and refines the direction; hallucination happens because the model predicts plausible text rather than checking truth. The lesson MUST include a "Real vs Toy" note comparing the Lesson 00 toy with a real chat AI (scale and parameters, context window, instruction tuning, sampling, memory limited to the conversation). The section MUST NOT leave any part of the mechanism as unexplained magic.

#### Scenario: Learner understands why prompting works
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 01
- **THEN** they find plain-language explanations of next-token continuation, the context window, why instructions, examples, step-by-step requests, temperature, and iteration matter, why hallucination happens, and how a real chat AI differs from the Lesson 00 toy

### Requirement: Hands-on exercises with model answers
`exercises.ipynb` SHALL contain at least three exercises with workspace cells the learner completes in their chat AI — for example: rewrite a vague prompt into a specific one using task, context, and format; add two few-shot examples and compare the reply; ask for step-by-step reasoning on a small reasoning question; verify a factual claim — and solutions MUST be provided in a clearly separated file or section with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with workspace cells and a clearly separated solutions file containing example prompts and what-to-look-for notes

### Requirement: Markdown-only companion worksheet
Lesson 01's `lesson.ipynb` and `exercises.ipynb` SHALL be markdown-only notebooks — no code cells, no imports, no network calls — that guide the learner through the browser practice, so they open and run in Google Colab, Jupyter, and JupyterLite without executing anything.

#### Scenario: Worksheet opens and runs everywhere without code
- **WHEN** a learner opens and runs `lesson.ipynb` or `exercises.ipynb` in Colab, Jupyter, or JupyterLite
- **THEN** the notebook contains no code cells, completes without errors, and guides the browser practice

### Requirement: Observable self-check for a no-code lesson
`lesson.ipynb` SHALL end with a self-check checklist of observable results from the learner's chat AI replies — for example: the second reply names the requested audience, follows the requested format, and is noticeably more specific than the first — and the README "You should see" section SHALL reproduce that checklist. Because chat AI replies vary, the checklist MUST describe characteristics rather than require an exact reply text.

#### Scenario: Learner confirms the lesson worked
- **WHEN** a learner finishes Lesson 01
- **THEN** the final notebook cell and the README both present the same checklist of observable results, and every item can be checked against the learner's own chat AI replies
