## Why

Lesson 00 is published and teaches how a tiny next-word predictor works. The next step on the course roadmap (Part 0, Lesson 01) is the practical skill every learner needs immediately: using a chat AI well — writing a clear prompt, steering it with examples and step-by-step requests, iterating, and checking its answers. It is a browser-only, no-code lesson: it needs no API key, no install, and no paid account, so it fits the "for dummies" promise while giving learners a second, deeper look at how language models behave. Delivering it requires small, explicit amendments to `course-structure` because a browser-only chat lesson is neither offline nor "run" like a code example.

## What Changes

- Add `lessons/01-chat-ai/` — Lesson 01 "Using a chat AI well" — with `README.md`, a markdown-only `lesson.ipynb` worksheet, `exercises.ipynb`, and `solutions.ipynb`, following the five-step rhythm adapted for a no-code lesson: **Run** (paste a vague prompt into any free chat AI) → **See** (notice the generic answer) → **Tweak** (rewrite one prompt with a clear task, context, and format) → **Name It** (prompting / prompt engineering) → **Understand** (Concepts & Definitions, Theory in plain words, Real vs Toy).
- Teach the basic-perspective theory behind prompting: a chat AI is Lesson 00's next-token predictor scaled up; it re-reads the conversation within its context window and predicts tokens one at a time; instructions and examples shift likely continuations; step-by-step requests give it more tokens to work through; temperature controls randomness; iteration reshapes the context; hallucination happens because plausible text is not the same as true.
- Add Lesson 01's terms to `GLOSSARY.md` (alphabetical, linking to the lesson) and the lesson's "Concepts & Definitions" term cards — e.g. chat AI, prompt, prompt engineering, context window, few-shot examples, chain-of-thought, temperature, hallucination — with define-before-use throughout.
- Update the root `README.md` course map to mark Lesson 01 as published (with a link) and add Part 0 to the coverage section, keeping Lesson 00 as the single "Start here" entry.
- Amend the `course-structure` spec: (a) browser-only chat lessons are exempt from the offline requirement but MUST need no API key, no install, and no paid account; (b) no-code lessons end their notebook with a self-check checklist of observable results instead of a printed/asserted success marker.

## Capabilities

### New Capabilities
- `lesson-01-chat-ai`: The behavioral requirements of Lesson 01 — its single learning objective, the browser-only no-code path using any free chat AI, the five-step example-first flow, definitions coverage, basic-perspective theory of prompting, hands-on exercises with model answers, and the self-check success checklist.

### Modified Capabilities
- `course-structure`: "Account-free, key-free compatibility for foundational lessons" is modified to scope the offline/no-account rule to executable lessons and define the no-key, no-install, no-paid-account rule for browser-only chat lessons; "Explicit success check per lesson" is modified to allow a self-check checklist for no-code lessons.

## Impact

- New files only under `lessons/01-chat-ai/` (`README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`); updated `README.md` and `GLOSSARY.md` at the repo root.
- No Python code, dependencies, or validator behavior changes expected: the lesson notebook is markdown-only (no code cells, no network calls), so `scripts/validate.py` still executes it as a no-op and checks its README sections and glossary rows. The chat AI practice happens in the learner's browser, outside the repo.
- `course-structure` main spec gains two modified requirements; all other main specs (`pilot-lesson-hello-ai`, `example-validation`) are unchanged.
