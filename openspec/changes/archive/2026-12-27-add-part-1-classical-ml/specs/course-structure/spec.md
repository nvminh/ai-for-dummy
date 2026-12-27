## MODIFIED Requirements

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
