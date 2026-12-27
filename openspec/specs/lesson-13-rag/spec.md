# lesson-13-rag Specification

## Purpose

Defines Lesson 13 "RAG: chat with your own documents" — build a mini retrieval-augmented generation pipeline over bundled documents: chunk, embed, retrieve, then answer with citations.

## Requirements

### Requirement: Single learning objective
Lesson 13 SHALL teach exactly one idea: retrieval-augmented generation (RAG) finds the most relevant pieces of your own documents and puts them in the prompt so the model answers from them — adding private knowledge and reducing hallucination. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 13
- **THEN** the "Name It" section states that RAG retrieves relevant document chunks and gives them to the model as context so its answer is grounded in those documents

### Requirement: Mini RAG pipeline example
`lesson.ipynb` SHALL use a small bundled original document set (no download), split it into chunks, retrieve the top matching chunks for a question, and call the free-tier LLM API through the shared helper (`shared/llm.py`, key from `GEMINI_API_KEY`) to answer with citations to the retrieved chunks. Retrieval MUST work without an API key using a simple local similarity fallback, and API-dependent cells MUST skip with a friendly setup message when the key is missing while deterministic local retrieval assertions still run and complete.

#### Scenario: Example answers from the documents with a key
- **WHEN** a learner with `GEMINI_API_KEY` set runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the retrieved chunks, an answer that cites them, and the success marker

#### Scenario: Example retrieves without a key
- **WHEN** a learner without an API key runs `lesson.ipynb` top-to-bottom
- **THEN** the local retrieval returns the same top chunk for the fixed test question, API cells print a friendly message explaining how to set the free key, and the notebook prints the success marker

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN runs the RAG pipeline; SEE explains the retrieved chunks and the grounded answer; TWEAK changes exactly one thing (for example chunk size, top-k, or the question) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 13 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one setting and compares

### Requirement: Definitions coverage for Lesson 13
Lesson 13 SHALL define, in plain language as term cards and in the course glossary, at least the terms: retrieval-augmented generation (RAG), chunking, vector search, retrieval, grounding, and citation. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 13 (terms already defined earlier, such as embedding and context window, keep their meanings).

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 13
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 13

### Requirement: Basic-perspective theory of RAG
Lesson 13 SHALL explain, using everyday language: the RAG steps one by one (chunk the documents, embed the chunks, embed the question, compare by similarity, put the best chunks in the prompt, ask for an answer that cites them); why retrieval plus the context window improves grounding; the limits (bad retrieval gives bad answers, and the model can still get things wrong); and a "Real vs Toy" note. It MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands the RAG pipeline
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 13
- **THEN** they find plain-language explanations of chunking, retrieval by similarity, grounding with citations, and RAG's limits

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: change the chunk size or top-k and compare, ask a question the documents cannot answer, and add a new document to the corpus — and solutions MUST be provided in a clearly separated `solutions.ipynb` file with example prompts and "what to look for" notes.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic local retrieval outputs and print a success marker, and `README.md` SHALL reproduce that expected output and describe what to look for in the model-dependent replies.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic local outputs and prints a success marker matching the expected output shown in the README
