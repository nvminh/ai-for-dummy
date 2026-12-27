## MODIFIED Requirements

### Requirement: Account-free, key-free compatibility for foundational lessons
Foundational executable lessons — Lesson 00 and all Parts 1–2 lessons — SHALL run without network access, API keys, or a GPU so they can also be executed in a no-account browser environment (JupyterLite/Pyodide). Lesson 00 MUST use only the Python standard library. Browser-only chat lessons (Lesson 01) are exempt from the offline rule, but SHALL require no API key, no software install, and no paid account, and SHALL work with any free chat AI the learner can use in a browser.

#### Scenario: Foundational lesson runs with no account and no key
- **WHEN** a foundational executable lesson notebook is executed offline with only its declared dependencies
- **THEN** it completes successfully with no API key, no network calls, and no GPU

#### Scenario: Browser-only chat lesson needs no key or install
- **WHEN** a learner completes a browser-only chat lesson using any free chat AI
- **THEN** no API key, no software install, and no paid account are required

### Requirement: Explicit success check per lesson
Each lesson notebook SHALL end with an observable success check that tells the learner what they should see: code lessons end with a printed or asserted success marker plus expected output, while no-code chat lessons end with a self-check checklist of observable results their chat AI replies should show (for example, a specific, audience-appropriate, formatted answer). The lesson README SHALL reproduce that expected output or checklist so the learner can tell unambiguously whether the example worked.

#### Scenario: Learner verifies the example worked
- **WHEN** a learner finishes running a code lesson's `lesson.ipynb`
- **THEN** the final cell prints or asserts a success marker matching the "you should see" output shown in the README

#### Scenario: Learner verifies a no-code lesson
- **WHEN** a learner finishes a no-code chat lesson
- **THEN** the lesson notebook ends with a self-check checklist matching the README's "You should see" section, and every item can be checked from the learner's chat AI replies
