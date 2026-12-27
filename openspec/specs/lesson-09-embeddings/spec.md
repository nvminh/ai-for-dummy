# lesson-09-embeddings Specification

## Purpose

Defines Lesson 09 "Embeddings: meaning as numbers" — build word embeddings from a bundled text with co-occurrence counting and SVD, show that words used in similar contexts become nearby vectors, and survey the other neural-network families (RNN/LSTM, autoencoder, GAN, diffusion) in plain words.

## Requirements

### Requirement: Single learning objective
Lesson 09 SHALL teach exactly one idea: an embedding is a list of numbers (a vector) that represents the meaning of something — words used in similar contexts get similar vectors. The lesson MUST state this takeaway in plain language in a "Name It" section with no math or jargon.

#### Scenario: Learner leaves with the takeaway
- **WHEN** a learner completes Lesson 09
- **THEN** the "Name It" section states that an embedding turns a word into a vector of numbers so that words with similar meanings are close together

### Requirement: Word-embedding example built from bundled text
`lesson.ipynb` SHALL use a bundled original short text (no download) and numpy/scikit-learn only: count which words appear near each other (co-occurrence within a window), reduce the counts to a small number of dimensions with SVD (dimensionality reduction), compute cosine similarity for chosen word pairs, and print the nearest neighbors of chosen words. It MUST use a fixed seed, run CPU-only with no API key, and run in Google Colab, locally, and in JupyterLite/Pyodide (numpy/scikit-learn are available there).

#### Scenario: Example produces meaningful neighbors
- **WHEN** a learner runs `lesson.ipynb` top-to-bottom
- **THEN** it prints the nearest-neighbor words and similarity values for the fixed example words, and the success marker, with no download, no API key, and no GPU

#### Scenario: Example is deterministic
- **WHEN** the notebook is run twice with the same fixed seed
- **THEN** the printed similarity values and neighbor lists are identical

### Requirement: Five-step example-first flow
The lesson SHALL follow the RUN → SEE → TWEAK → NAME IT → UNDERSTAND rhythm in order: RUN builds the embeddings; SEE explains why the nearest neighbors make sense; TWEAK changes exactly one thing (vector size, window size, or the chosen word) and compares; NAME IT states the takeaway; UNDERSTAND contains "Concepts & Definitions", "Theory in plain words", and a "Real vs Toy" note.

#### Scenario: Lesson follows the five-step rhythm
- **WHEN** the Lesson 09 README and notebook are reviewed
- **THEN** the sections appear in the order Run, See, Tweak, Name It, Understand, and the tweak changes exactly one setting and compares the output

### Requirement: Definitions coverage for Lesson 09
Lesson 09 SHALL define, in plain language as term cards and in the course glossary, at least the terms: embedding, vector, cosine similarity, dimension, dimensionality reduction (SVD), and the other neural-network families: recurrent neural network (RNN), long short-term memory (LSTM), autoencoder, generative adversarial network (GAN), and diffusion. Lessons MUST define a term before using it, and every term defined MUST appear in `GLOSSARY.md` linking to Lesson 09.

#### Scenario: Learner can look up every term used
- **WHEN** a learner finishes Lesson 09
- **THEN** every technical term used in the lesson has a one-sentence plain-language definition at or before its first use, and each listed term has an entry in `GLOSSARY.md` linking to Lesson 09

### Requirement: Basic-perspective theory of embeddings and network families
Lesson 09 SHALL explain, using everyday language and at most everyday arithmetic: meaning as numbers; why words in similar contexts get similar vectors; cosine similarity as the angle between two arrows (near = similar); how real embeddings are learned as parameters inside neural networks; and a plain-language explanation of how RNN/LSTM (sequence memory), autoencoders (compress and reconstruct), GANs (a generator–discriminator contest), and diffusion (removing noise step by step) work. It MUST include a "Real vs Toy" note and MUST NOT leave any mechanism as unexplained magic.

#### Scenario: Learner understands embeddings and the other families
- **WHEN** a learner reads the "Theory in plain words" and "Real vs Toy" sections of Lesson 09
- **THEN** they find plain-language explanations of vectors, cosine similarity, how embeddings are learned, and the basic idea behind RNN/LSTM, autoencoders, GANs, and diffusion

### Requirement: Hands-on exercises with separated solutions
`exercises.ipynb` SHALL contain at least three exercises with TODO cells — for example: change the vector size or window size, look up the nearest neighbors of different words, and find the "odd one out" using similarity — and solutions MUST be provided in a clearly separated `solutions.ipynb` file.

#### Scenario: Learner practices and then checks
- **WHEN** a learner opens `exercises.ipynb`
- **THEN** they find at least three exercises with TODO cells and a clearly separated `solutions.ipynb`

### Requirement: Observable success check
`lesson.ipynb` SHALL end with an assertion on its deterministic outputs (the top neighbor and similarity value for the fixed word with the fixed seed) and print a success marker, and `README.md` SHALL reproduce that expected output.

#### Scenario: Learner confirms success
- **WHEN** the final cell of `lesson.ipynb` runs
- **THEN** it asserts the deterministic outputs and prints a success marker matching the expected output shown in the README
