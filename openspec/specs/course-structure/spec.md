# course-structure Specification

## Purpose

Defines the repository-level course map, the anatomy every lesson must follow, the basic-perspective definitions and theory standard, and the ways a learner can enter and run any lesson — free online (Google Colab, JupyterLite) or locally — so the course stays consistent as lessons are added.

## Requirements

### Requirement: Course map at the repository root
The repository root `README.md` SHALL present the course as four parts — (0) Hello, AI; (1) Classical ML; (2) Neural Nets & Deep Learning; (3) Language Models, Build & Be Safe — and SHALL identify a ~12-lesson core path plus optional extras. It MUST provide a single "Start here" entry pointing to Lesson 00, MUST mark each lesson as published or planned, and MUST list the models and theories each part covers so learners can see the full conceptual coverage of the course.

#### Scenario: Newcomer finds where to start
- **WHEN** a learner opens the repository root README
- **THEN** they see the four-part course map, the recommended core path, the models-and-theories coverage per part, and one "Start here" link to Lesson 00

### Requirement: Uniform lesson folder anatomy
Every lesson SHALL live in its own folder `lessons/<NN-slug>/` containing at minimum `README.md` (a math-free explanation of the lesson's idea), `lesson.ipynb` (the runnable example), and `exercises.ipynb` (hands-on practice). Each lesson MUST target exactly one core idea; the hands-on example MUST be completable in about 15 minutes, and the explanation sections MUST stay concise (one-sentence term cards and one-screen theory).

#### Scenario: Lesson matches the anatomy
- **WHEN** a lesson folder is inspected
- **THEN** it contains `README.md`, `lesson.ipynb`, and `exercises.ipynb`, and its README states one learning objective

### Requirement: Concepts and definitions in every lesson
Every lesson `README.md` SHALL include a "Concepts & Definitions" section listing every new term the lesson introduces as a term card: the term, followed by a one plain-English-sentence definition (with an analogy or example where helpful). Lessons MUST define a term before using it (define-before-use), whether in the current lesson or an earlier one, and every term defined MUST also be recorded in the course glossary.

#### Scenario: Learner meets only defined terms
- **WHEN** a learner reads any lesson from the beginning
- **THEN** every technical term they encounter has been defined in plain English at or before its first use

#### Scenario: Lesson lists its concepts
- **WHEN** a lesson README is reviewed
- **THEN** it contains a "Concepts & Definitions" section covering every new term introduced by that lesson

### Requirement: Theory in plain words in every lesson
Every lesson `README.md` SHALL include a "Theory in plain words" section explaining how the lesson's model or mechanism works from a basic perspective: an everyday analogy, the mechanism step by step, optional worked arithmetic, and a "Real vs Toy" note stating what the simplified version leaves out compared with real systems. The section MUST NOT require math beyond everyday arithmetic and MUST NOT leave any part of the mechanism as unexplained magic.

#### Scenario: Learner understands why it works
- **WHEN** a learner reads a lesson's "Theory in plain words" section
- **THEN** the section explains the mechanism with an analogy, step-by-step plain language, and at most everyday arithmetic, and names what the real system adds beyond the simplified version

### Requirement: Course-wide glossary
The repository SHALL maintain a root `GLOSSARY.md` linked from the course map, listing every term defined in the course in alphabetical order with a one-sentence plain-English definition and a link to the lesson that introduces it. Every term defined in a lesson MUST be added to the glossary.

#### Scenario: Learner looks up a term
- **WHEN** a learner looks up a term in `GLOSSARY.md`
- **THEN** they find its one-sentence plain definition and the lesson that introduces it

#### Scenario: New lesson adds terms
- **WHEN** a lesson defines a new term
- **THEN** the glossary contains an entry for that term linking to the lesson

### Requirement: One-click online entry
Each lesson `README.md` SHALL include an "Open in Colab" badge linking to its `lesson.ipynb` (and one for `exercises.ipynb`), and the notebook MUST run top-to-bottom in Google Colab without the learner installing anything or editing config beyond (a) a single documented bootstrap line, if any, and (b) for lessons that call a free LLM API (Part 3+), entering their free API key in Colab Secrets as documented in the README. Notebooks that need an API key MUST print a clear, friendly message explaining how to set it when the key is missing instead of raising a raw error.

#### Scenario: Learner runs the lesson in Colab
- **WHEN** a learner clicks the "Open in Colab" badge and runs all cells
- **THEN** the notebook executes end-to-end with no local installation and no setup cell beyond a single documented bootstrap line (if any)

#### Scenario: Learner runs an API-key lesson in Colab
- **WHEN** a learner adds their free API key in Colab Secrets as the README describes and clicks Run all
- **THEN** the notebook executes end-to-end without local installation, and when the key is missing it prints a friendly message explaining how to set the free key

### Requirement: Documented local run path
Each lesson `README.md` SHALL include local run instructions: how to install the course requirements and open the notebook (e.g. with Jupyter). A learner following those instructions MUST be able to run the lesson notebook top-to-bottom on a machine with Python 3 and no GPU.

#### Scenario: Learner runs the lesson locally
- **WHEN** a learner follows the README's local instructions on a machine with Python 3
- **THEN** the lesson notebook opens and executes top-to-bottom without errors

### Requirement: Account-free, key-free compatibility for foundational lessons
Foundational executable lessons — Lesson 00 and all Parts 1–2 lessons — SHALL require no API keys and no GPU, and SHALL NOT download datasets at runtime: all example data MUST be bundled with the lesson or generated inside it. The only allowed runtime download is Lesson 08's small public pretrained model and image subset. Foundational lessons SHALL run top-to-bottom in Google Colab with no installation step (using libraries preinstalled in Colab) and locally after installing the declared course requirements. Lessons whose libraries are available in Pyodide — Lesson 00, the Part 1 scikit-learn lessons, and the numpy-based Part 2 lessons — SHALL remain executable in a no-account browser environment (JupyterLite/Pyodide); the PyTorch lessons (07–08) run in Google Colab or local Python. Lesson 00 MUST use only the Python standard library. Browser-only chat lessons (Lesson 01) are exempt from the offline rule, but SHALL require no API key, no software install, and no paid account, and SHALL work with any free chat AI the learner can use in a browser.

#### Scenario: Foundational lesson runs with no account and no key
- **WHEN** a foundational executable lesson notebook is executed with only its declared dependencies and bundled data
- **THEN** it completes successfully with no API key, no GPU, and no dataset download

#### Scenario: Browser-only chat lesson needs no key or install
- **WHEN** a learner completes a browser-only chat lesson using any free chat AI
- **THEN** no API key, no software install, and no paid account are required

#### Scenario: Library-based lesson runs in Colab and locally
- **WHEN** a learner runs a Part 1 lesson in Google Colab or locally after installing the declared requirements
- **THEN** the notebook completes top-to-bottom with no installation step in Colab and no API key or GPU anywhere

#### Scenario: PyTorch lesson runs in Colab or local Python
- **WHEN** a learner runs a PyTorch lesson (07–08) in Google Colab or a local Python environment with the declared requirements
- **THEN** it completes without an API key and without a GPU (Lesson 08 may download a small pretrained model and image subset at runtime)

### Requirement: Explicit success check per lesson
Each lesson notebook SHALL end with an observable success check that tells the learner what they should see: code lessons end with a printed or asserted success marker plus expected output, while no-code chat lessons end with a self-check checklist of observable results their chat AI replies should show (for example, a specific, audience-appropriate, formatted answer). The lesson README SHALL reproduce that expected output or checklist so the learner can tell unambiguously whether the example worked.

#### Scenario: Learner verifies the example worked
- **WHEN** a learner finishes running a code lesson's `lesson.ipynb`
- **THEN** the final cell prints or asserts a success marker matching the "you should see" output shown in the README

#### Scenario: Learner verifies a no-code lesson
- **WHEN** a learner finishes a no-code chat lesson
- **THEN** the lesson notebook ends with a self-check checklist matching the README's "You should see" section, and every item can be checked from the learner's chat AI replies

### Requirement: Free-tier LLM API access for Part 3+ lessons
Part 3 and later lessons that call an LLM SHALL use a free-tier API that requires no paid account, and SHALL read the API key from Colab Secrets or an environment variable / local `.env` file (which is git-ignored). API keys MUST NOT be hard-coded, committed, or printed. Each such lesson README SHALL explain how to obtain a free key, and notebooks SHALL fail gracefully with a friendly message when the key is missing.

#### Scenario: Key is never committed or echoed
- **WHEN** a learner runs a Part 3 lesson in Colab or locally
- **THEN** the API key is read from Colab Secrets or an environment variable / `.env`, and it never appears in the notebook, its outputs, or the repository

#### Scenario: Missing key gives a friendly message
- **WHEN** a learner runs a Part 3 lesson without setting their API key
- **THEN** the notebook prints a clear message explaining how to get and set a free API key, and its deterministic local parts still complete

#### Scenario: Key is free
- **WHEN** a learner follows a lesson README to obtain an API key
- **THEN** they can obtain a free-tier key without entering payment details
