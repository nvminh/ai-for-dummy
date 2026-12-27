# Lesson 14 — A tiny agent

A chat model answers in one shot. An **agent** wraps the model in a loop: the model chooses a **tool**, your program runs it, the result goes back to the model, and the loop continues until the model can answer — all bounded by **guardrails** (limits that keep it safe and bounded) like a **step limit** (the maximum number of loop steps). In this lesson you'll build a tiny agent with three local tools and a maximum of five steps.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/14-agent/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/14-agent/exercises.ipynb)

> **The one idea:** an agent loops through choose-tool → run-tool → observe until the model gives a final answer, with a step limit as its guardrail.

## What you'll do

- Define three **tools**: a calculator, a capital lookup, and a letter counter — and test them directly (key-free).
- With the free API key: run the **agent loop** where the model picks a tool, your program runs it, and the observation goes back into the context.
- Watch the **step limit** guardrail stop an agent that does not finish.
- Meet the vocabulary: agent, **agent loop** (plan–act–observe), tool, guardrail, step limit.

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

Then open `lessons/14-agent/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 14 calls a live LLM API with your free key, so it runs in Google Colab or local Python — not in JupyterLite.

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
calculator('12 * 7') -> 84
lookup_capital('france') -> Paris
letter_count('Paris') -> 5
No API key set yet — skipping the live agent run.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No API key set yet — skipping this API call.
✅ Success! Your tools and guardrail are ready.
```

With a key set, the setup line reads `Free API key found: True`, and the agent prints its steps (`Step 1: lookup_capital(...) -> Paris`, `Step 2: letter_count(...) -> 5`, `Step 3: final answer -> ...`) in place of the skip message.

## What just happened

You built a tiny **agent**: the model reads the question and the history, replies with `{"tool": ..., "arguments": ...}`, your program runs the tool and appends the result as an observation, and the loop repeats until the model answers. The **step limit** (`MAX_STEPS`) is a **guardrail**: if the loop has not finished after that many steps, it stops.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as tool, function calling, context window, and hallucination) keep the meanings they had there.

- **agent** — a program that loops: an LLM chooses an action (often a tool), the program runs it, and the result goes back to the model until it gives a final answer.
- **agent loop** — the repeated cycle plan → act → observe: the model plans, the program acts (runs a tool), and the result is observed and added to the context.
- **tool** — a function your program lets the model call (introduced in Lesson 12).
- **guardrail** — a limit or check that keeps an agent (or any AI system) safe and bounded, such as a maximum number of steps or a list of allowed tools.
- **step limit** — the maximum number of loop steps an agent may take before it is stopped.

## Theory in plain words

### What is an agent?

A chat model answers in one shot. An **agent** is a loop around the model that lets it *act* between answers:

1. **Plan** — the model reads the question and the history, and decides: call a tool, or answer?
2. **Act** — the program runs the chosen tool with the model's arguments.
3. **Observe** — the result goes back into the context as text (an observation).
4. Repeat until the model replies with a final answer — or the **step limit** stops the loop.

That cycle is the **agent loop**. In code it is the same JSON pattern from Lesson 12, repeated in a `for` loop bounded by `MAX_STEPS`.

### A worked example

For "What is the capital of France, and how many letters are in its name?":

- Step 1: the model asks `lookup_capital({"country": "France"})` → the program runs it → "Paris".
- Step 2: the model asks `letter_count({"text": "Paris"})` → the program runs it → 5.
- Step 3: the model has both observations, so it replies `{"answer": "Paris, which has 5 letters."}`.

Notice that each observation becomes part of the context — just like a retrieved chunk in RAG.

### Why guardrails?

An agent chooses its own steps, and that brings new risks: **endless loops** (calling the same tool again and again), **the wrong tool**, **invented arguments**, and **runaway cost** (every step is another API call). **Guardrails** bound the loop:

- a **step limit** (our `MAX_STEPS = 5`),
- only the tools in `TOOLS` can be called (unknown names are rejected),
- arguments are checked by the tool functions themselves,
- results are kept short so the context does not explode.

Real agents add more guardrails: human approval for dangerous actions, spending limits, logging every step, and tests.

### Real vs Toy

| | This toy agent (Lesson 14) | Real agents |
|---|---|---|
| Tools | 3 tiny Python functions | search, files, calendars, code execution, payment APIs |
| Loop | JSON decisions, max 5 steps | the same loop, more steps and more tool types |
| Safety | list of allowed tools, step limit | permissions, human approval, spending and rate limits, tests |
| Memory | the growing context | the context plus external memory |

The loop — plan, act, observe, repeat — is the same everywhere: the agent is a model plus a loop plus tools plus guardrails.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: add a new tool, lower the step limit, and ask a question that needs two tools in a row. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
