# example-validation Specification

## Purpose

Keeps the example-first course trustworthy by automatically executing every lesson notebook and asserting its expected output, so broken or drifted examples are caught before a learner hits them.

## Requirements

### Requirement: Single-command notebook validation
The repository SHALL provide one validation command that executes each lesson notebook top-to-bottom headlessly (without a browser) and reports a per-lesson pass/fail summary. The command MUST exit with a non-zero status if any notebook raises an error or fails an embedded assertion.

#### Scenario: All lessons pass
- **WHEN** a maintainer runs the validation command on a healthy course
- **THEN** every lesson notebook is executed headlessly, a per-lesson pass summary is printed, and the command exits with status zero

#### Scenario: A notebook breaks
- **WHEN** a cell in a lesson notebook raises an exception
- **THEN** the validation command exits non-zero and names the failing lesson and cell

### Requirement: Machine-checkable expected output
Lesson notebooks SHALL embed a machine-checkable assertion on their expected output (for example, a final cell asserting the deterministic sentence and success marker produced with the fixed seed), so validation detects semantic drift and not only crashes.

#### Scenario: Output drifts unexpectedly
- **WHEN** a change to the example or its seed text alters the expected output without updating the assertion
- **THEN** validation fails on the output assertion and exits non-zero

### Requirement: Validation tooling kept separate from learner dependencies
Validation-only dependencies (such as a headless notebook runner) SHALL be declared separately from the learner `requirements.txt` so that a learner installing lesson requirements does not pull in maintainer tooling.

#### Scenario: Learner installs only lesson requirements
- **WHEN** a learner installs the course `requirements.txt`
- **THEN** no validation-only dependency is required to run any lesson notebook
