## MODIFIED Requirements

### Requirement: One-click online entry
Each lesson `README.md` SHALL include an "Open in Colab" badge linking to its `lesson.ipynb` (and one for `exercises.ipynb`), and the notebook MUST run top-to-bottom in Google Colab without the learner installing anything or editing config beyond (a) a single documented bootstrap line, if any, and (b) for lessons that call a free LLM API (Part 3+), entering their free API key in Colab Secrets as documented in the README. Notebooks that need an API key MUST print a clear, friendly message explaining how to set it when the key is missing instead of raising a raw error.

#### Scenario: Learner runs the lesson in Colab
- **WHEN** a learner clicks the "Open in Colab" badge and runs all cells
- **THEN** the notebook executes end-to-end with no local installation and no setup cell beyond a single documented bootstrap line (if any)

#### Scenario: Learner runs an API-key lesson in Colab
- **WHEN** a learner adds their free API key in Colab Secrets as the README describes and clicks Run all
- **THEN** the notebook executes end-to-end without local installation, and when the key is missing it prints a friendly message explaining how to set the free key

## ADDED Requirements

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
