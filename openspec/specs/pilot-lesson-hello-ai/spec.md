# pilot-lesson-hello-ai Specification

## Purpose

Defines Lesson 00 "Hello, AI" — the pilot lesson that proves the example-first format. A complete beginner runs a tiny language model built from pure Python, sees a word-by-word predictor work, tweaks it, learns the definitions and basic-perspective theory behind next-word prediction, and leaves with one mental model: AI learns patterns from examples and uses them to predict what comes next.

## Requirements

### Requirement: Single learning objective
Lesson 00 SHALL teach exactly one idea: an AI learns patterns from examples and uses them to predict what comes next, and a language model is a next-word predictor at massive scale. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 00
- **THEN** the final "Name It" section states the single-sentence takeaway that a next-word predictor is a miniature language model and that real LLMs do the same thing at massive scale

### Requirement: Pure-Python next-word predictor example
`lesson.ipynb` SHALL build a next-word predictor from an embedded short original text using only the Python standard library, and SHALL generate a sentence starting from a chosen seed word. It MUST NOT require third-party packages, network access, API keys, or a GPU, and MUST produce identical output across runs and across runtimes when the random seed is fixed.

#### Scenario: Example runs everywhere
- **WHEN** a learner runs every cell of `lesson.ipynb` top-to-bottom in Google Colab, JupyterLite, or local Jupyter
- **THEN** every cell completes without error and a generated sentence is displayed

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed random seed
- **THEN** the generated sentence and printed outputs are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: a runnable example, an explanation of what the learner should see, a tweak in which the learner changes exactly one thing (such as the seed word, the randomness, or the training text) and observes how the output changes, the plain-language naming of the concept, and an UNDERSTAND stage comprising "Concepts & Definitions" (term cards), "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the lesson notebook and README are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, where Understand contains Concepts & Definitions, Theory in plain words, and Real vs Toy, and the tweak section asks the learner to change exactly one parameter and compare the output

### Requirement: Definitions coverage for Lesson 00
The lesson SHALL define, in plain language as term cards and in the course glossary, at least the terms: artificial intelligence, machine learning, model, data (training text), pattern, prediction, probability, language model, next-word prediction, token (marked as a forward reference to real LLMs), and random seed. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md`.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 00
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 00

### Requirement: Basic-perspective theory of next-word prediction
The lesson SHALL explain the theory of next-word prediction using everyday arithmetic only: the chance that a word comes next is estimated from how often it followed the current word in the training text (how many times the pair occurred divided by how many times the current word occurred); why always picking the most likely word can loop; why picking randomly adds variety; why more text improves the estimates; and a "Real vs Toy" note covering at least words vs tokens, one-word context vs long context, a count table vs learned weights (parameters), and toy scale vs real LLM scale. The section MUST NOT use math beyond everyday arithmetic and MUST NOT leave the mechanism as unexplained magic.

#### Scenario: Learner understands the why at a basic level
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 00
- **THEN** they find a plain-language explanation of counting-based next-word probability, greedy looping, sampling variety, and data scale, plus the Real-vs-Toy differences, with no math beyond everyday arithmetic

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: feed the predictor your own text, change how "adventurous" its word choices are, and break it on purpose to see a failure mode — and solutions MUST be provided in a clearly separated section or file so learners can attempt first and check afterward.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated solutions section

### Requirement: Optional real-LLM comparison without adding friction
The lesson SHALL explain in a callout that real LLMs perform the same next-token prediction at massive scale, and MAY offer an optional extension to try a free LLM API. Completing the core Lesson 00 path MUST NOT require an API key or any account beyond the executor itself.

#### Scenario: Learner completes the lesson without a key
- **WHEN** a learner with no API keys and no accounts runs the core lesson path in Colab, JupyterLite, or locally
- **THEN** the core path completes successfully and any real-LLM API extension is clearly marked optional

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion or print of a deterministic success marker alongside the generated sentence, and `README.md` SHALL show that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it outputs the deterministic generated sentence and a success marker that matches the expected output shown in the README
