# Lesson 16 — Hallucination & how to verify

A language model predicts plausible text, not checked truth — so it can sound certain and still be wrong. In this lesson you'll practise **verification**: check claims against a trusted source, score the results (supported, wrong, unverifiable), and learn how **grounding**, **citations**, **evals** (fixed test questions you re-run) and **benchmarks** (standard tests) fit into a repeatable workflow.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/16-hallucination/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/16-hallucination/exercises.ipynb)

> **The one idea:** a model produces plausible text rather than checked truth, so claims must be verified against trusted sources.

## What you'll do

- Read a bundled source sheet (a fictional protocol invented for this lesson) and a five-step **verification** checklist.
- Score five claims against the source: supported, wrong, or unverifiable — and check the counts.
- With the free API key: ask a real model about the fictional protocol *before* and *after* grounding it with the source.
- Meet **evals** (fixed test questions you re-run) and **benchmarks** (standard tests), and why models have a **knowledge cutoff** (the date of their newest training data).

**This lesson calls a free LLM API** (Google AI Studio / Gemini). You need a free key: see **Free API key** in the repository README, or run the notebook's setup cell — it prints friendly instructions when the key is missing. No API key is needed to follow the key-free parts.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — the helper uses only the Python standard library.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/16-hallucination/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 16's live grounding demo needs the LLM API, so it runs in Google Colab or local Python — not in JupyterLite (the key-free verification parts work anywhere).

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
Verification checklist:
1. Name the claim you want to check.
2. Find a trusted source (a fact list, a manual, an official website).
3. Compare the claim with the source, word for word.
4. Record the result: supported, wrong, or unverifiable.
5. For anything that matters, ask a second source or a person.
Verification summary: {'supported': 2, 'wrong': 2, 'unverifiable': 1}
No API key set yet — skipping the live hallucination demo.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
{'supported': 2, 'wrong': 2, 'unverifiable': 1}
✅ Success! You have a verification workflow.
```

With a key set, the setup line reads `Free API key found: True`, and the live demo prints the model's answers to two questions about the fictional protocol — once without the source and once grounded with the bundled source. Compare: the grounded answers follow the source; the ungrounded ones may invent details.

## What just happened

You used the verification checklist on five claims about a fictional protocol: 2 supported, 2 wrong, 1 unverifiable. With a key, you saw the difference grounding makes — the same model, asked the same questions, with the source placed in the prompt and told to say "I do not know" when the source is silent. **Verification** is how you catch the difference; **evals** and **benchmarks** are how you make checking repeatable.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as hallucination, grounding, citation, retrieval-augmented generation (RAG), and prompt template) keep the meanings they had there.

- **verification** — checking a claim against a trusted source before you rely on it.
- **evaluation (evals)** — a fixed set of test questions you run again and again to see whether a model (or a prompt) is getting better or worse.
- **benchmark** — a standard, published set of tests used to compare models with each other.
- **knowledge cutoff** — the date of the newest information a model's training data contained; the model cannot know events after that unless you tell it.

## Theory in plain words

### Why do models make things up?

A language model is trained to predict plausible next tokens (Lesson 10). Plausible is not the same as true:

- There is no truth-checking step inside the model: a confidently wrong sentence is produced exactly the same way as a confidently right one.
- The model only knows what was in its training data, up to its **knowledge cutoff** — nothing newer, and none of your private facts — unless you put them in the context.
- When asked about something rare, recent, or fictional, the model still predicts fluent, confident text: that is **hallucination** (Lesson 01).

### How grounding helps

If you give the model the source in the prompt and say "answer ONLY from the source, and say you don't know if it does not contain the answer", the next-token prediction is conditioned on real text instead of vague memory. Asking for **citations** (which note or source each claim came from) makes the answer checkable. That is **grounding** (you built the RAG version in Lesson 13).

### A verification workflow

1. **Name the claim** you want to check.
2. **Find a trusted source** (a fact list, a manual, an official website).
3. **Compare** the claim with the source, word for word.
4. **Record the result:** supported, wrong, or unverifiable.
5. **For anything that matters**, ask a second source or a person.

### Evals and benchmarks

Checking one answer by hand is slow. An **evaluation (evals)** is a fixed set of test questions you run again and again — with the answers you expect — so you can see whether a model, a prompt, or your whole app is getting better or worse. A **benchmark** is a standard, published set of such tests used to compare models with each other. Beware: a benchmark score is an average, and a model that aces a benchmark can still be wrong on your task — so write your *own* small eval for what you care about.

### Real vs Toy

| | This toy (Lesson 16) | Real verification |
|---|---|---|
| Source | a bundled fictional fact sheet | primary sources, official websites, databases |
| Claims checked | 5 claims in a sheet | every important claim, with citations |
| Evals | a list of questions and expected answers | automated eval suites run on every change |
| Benchmarks | — | public benchmarks, plus your own task-specific tests |

The workflow is the same at every scale: check claims against trusted sources, record the result, and re-run your eval when anything changes.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: write your own verification checklist, catch a made-up citation, and write three test questions for an eval. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
