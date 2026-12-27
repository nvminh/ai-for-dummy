## Context

See `proposal.md` — Why. The pilot change `add-ai-course-pilot` is archived and its specs are now main specs under `openspec/specs/` (`course-structure`, `pilot-lesson-hello-ai`, `example-validation`). The established standards apply to every new lesson: lesson folder anatomy (`README.md`, `lesson.ipynb`, `exercises.ipynb`), "Concepts & Definitions" term cards, "Theory in plain words" with a "Real vs Toy" note, define-before-use, a course-wide glossary, an explicit success check, and a basic-perspective presentation.

The roadmap from the archived design lists Lesson 01 as Part 0 (Hello, AI), optional (○): "Using a chat AI well (browser only, no code)". Lesson 00 taught the next-word predictor; Lesson 01 is the practical prompting skill that builds directly on it.

## Goals / Non-Goals

**Goals:**
- Deliver Lesson 01 as a browser-only, no-code lesson (README + markdown-only `lesson.ipynb`/`exercises.ipynb` + `solutions.ipynb` with model answers).
- Teach the prompting skills — clear task/context/format, few-shot examples, step-by-step reasoning, iteration, verification — and the basic-perspective theory of why they work.
- Keep the course glossary, root README course map, and `course-structure` spec coherent with browser-only lessons.

**Non-Goals:**
- Calling an LLM from code or managing API keys (Part 3, Lessons 10–15).
- Provider-specific tutorials, account walkthroughs, or comparing chat AIs.
- Lessons 02+ or any other Part 0 lesson.
- Hosting JupyterLite (unchanged from the pilot).
- Changing `scripts/validate.py` (expected to handle markdown-only notebooks as-is; verify during apply).

## Decisions

### 1. Lesson concept: steering next-token prediction with a prompt

One idea: **a chat AI continues the conversation one token at a time, so your prompt steers it.** The lesson teaches a compact prompting recipe (task + context/audience + format), examples (few-shot), step-by-step (chain-of-thought), iteration, and verification, in the five-step rhythm adapted for a browser:

- **RUN** — send a vague demo prompt to any free chat AI, e.g. `Tell me about space.`
- **SEE** — the reply is generic and unfocused: no particular audience, no required format; what to notice.
- **TWEAK** — change exactly one thing: the prompt. Send a specific prompt, e.g. `Explain three planets to a 10-year-old in three bullet points, each under 40 words.` Compare the two replies.
- **NAME IT** — what you just did is prompt engineering; plain-language takeaway.
- **UNDERSTAND** — Concepts & Definitions (term cards), Theory in plain words, Real vs Toy.

The demo prompt pair is fixed text in the README and notebook; the chat AI's replies vary by provider and day, which the self-check checklist accounts for.

### 2. Model-agnostic chat AI: no keys, no install, no paid account

Instructions are provider-independent: "open any free chat AI in your browser". The README lists at least two free options (e.g. ChatGPT free, Google Gemini, Claude free, Microsoft Copilot, DuckDuckGo AI Chat — verify what is current at build time), notes that free tiers may require a free account and have usage limits, and tells the learner to use whichever they can open. No API keys anywhere; Part 3 covers API access.

### 3. No-code notebook format

Lesson 01's `lesson.ipynb` and `exercises.ipynb` are **markdown-only worksheets**: no code cells, no imports, no network calls. They still open in Colab, Jupyter, and JupyterLite; "Run all" is a no-op. The actual practice happens in the learner's chat AI tab. `solutions.ipynb` is likewise markdown, with model prompts and "what to look for" notes. The README keeps the standard contract sections and includes the Colab badges for consistency, but "Run it" is centered on opening a chat AI.

### 4. Success check: a self-check checklist

Because chat AI replies are non-deterministic, Lesson 01 cannot assert an exact output. The final notebook cell and the README "You should see" section share one checklist of observable characteristics, for example:

- The second reply is clearly aimed at a 10-year-old (or is noticeably simpler than the first).
- It has three bullet points, each short (under about 40 words).
- It names three planets.
- It is noticeably more specific than the first reply.

### 5. Spec amendments to `course-structure`

- **"Account-free, key-free compatibility for foundational lessons" (MODIFIED):** the offline / no-account rule applies to foundational executable lessons (Lesson 00 and Parts 1–2); browser-only chat lessons (Lesson 01) are exempt from the offline rule but SHALL require no API key, no software install, and no paid account, and SHALL work with any free chat AI in a browser.
- **"Explicit success check per lesson" (MODIFIED):** code lessons keep a printed/asserted success marker; no-code lessons end with a self-check checklist of observable results reproduced in the README.

The requirement names are unchanged, so the delta uses `## MODIFIED Requirements` with the full updated requirement text and scenarios.

### 6. Glossary and root README

New terms added alphabetically to `GLOSSARY.md`, definitions matching the term cards, each linking to `lessons/01-chat-ai/README.md`:

- **chat AI (AI assistant)** — a chat interface to a large language model that replies to your messages in a conversation.
- **prompt** — the message or instructions you give a chat AI to get its response.
- **prompt engineering** — the skill of writing and refining prompts to get the answer you want.
- **context window** — how much text (measured in tokens) a chat AI can consider at once: your prompt, the conversation so far, and its reply all count toward it.
- **few-shot examples** — giving a chat AI a few examples of the input and the output you want so it copies the pattern.
- **chain-of-thought** — asking a chat AI to work through a problem step by step before giving its final answer.
- **temperature** — a setting that controls how random a model's next-token choices are: low is predictable, high is creative and varied.
- **hallucination** — when a chat AI states something false confidently because it predicted plausible-sounding text rather than checking facts.

Terms already defined in Lesson 00 (token, language model, LLM, model, prediction, etc.) are reused without redefinition. The root `README.md` marks Lesson 01 as published with a link, and adds a "Part 0 — Hello, AI" entry to the "What you will understand" coverage section covering Lessons 00 and 01. "Start here" stays Lesson 00.

### 7. Validation stays as-is

`scripts/validate.py` discovers `lessons/*/lesson.ipynb` and `solutions.ipynb`, executes them headlessly, and checks README headings ("Concepts & Definitions", "Theory in plain words") and glossary rows for every `**term**` card. Markdown-only notebooks have zero code cells and should execute as a no-op — verify during apply; only if the runner actually errors would a minimal accommodation be needed (and it would be surfaced, not silently folded in).

## Risks / Trade-offs

- **Chat AI provider churn (free tiers, signup rules, interfaces change)** → model-agnostic instructions, at least two listed options verified at build time, no provider-specific steps.
- **Non-deterministic replies make "you should see" fuzzy** → a checklist of characteristics (audience, format, specificity) instead of exact text.
- **"No code" lesson inside notebooks may confuse learners** → README leads with the browser chat path; notebooks are explicitly labeled companion worksheets.
- **Learners who cannot open a free chat AI** → lesson lists free options; it is a roadmap optional (○) lesson, so the core path does not depend on it.
- **Temperature may not be exposed in most chat interfaces** → presented as background theory in plain words, not a hands-on setting; the lesson does not require finding a slider.
- **Glossary / define-before-use drift** → validator checks glossary rows; define-before-use review task; terms reused from Lesson 00 point back to it.
- **Validator on markdown-only notebooks** → verified during apply; existing structural checks pick up Lesson 01's README automatically.

## Migration Plan

Greenfield addition. Rollback: delete `lessons/01-chat-ai/`, revert the `README.md` and `GLOSSARY.md` edits, and revert the `course-structure` spec modifications.

## Open Questions

- Exact list of free chat AI providers to name (verify current free options at build time).
