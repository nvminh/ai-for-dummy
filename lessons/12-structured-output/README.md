# Lesson 12 — Structured output & function calling

A chat reply is text for a human — a program needs data it can trust. In this lesson you'll get **structured output** — asking a model for a fixed, machine-readable format: **JSON** (a text format for data: field names in quotes with values after colons) that matches a **schema** (the list of fields and types required). You'll **parse** it (turn the text into a Python dictionary) and **validate** it (check the fields and types), then let the model use **function calling** (tool calling) to ask your Python code for help with a **tool** (a function your program lets the model call).

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/12-structured-output/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/12-structured-output/exercises.ipynb)

> **The one idea:** structured output lets programs use model answers as data, and function calling lets the model choose a tool that your program runs.

## What you'll do

- Define a small **JSON schema** and **validate** a parsed reply (key-free).
- Define two simple Python **tools** and check them directly (key-free).
- With the free API key: ask the model to extract event details as JSON, then run a small function-calling loop where the model picks a tool.
- Meet structured output, JSON, parsing, validation, and tool calling.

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

Then open `lessons/12-structured-output/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 12 calls a live LLM API with your free key, so it runs in Google Colab or local Python — not in JupyterLite.

## You should see

Without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
Valid sample: (True, 'valid')
Broken sample: (False, 'missing field: time')
calculator('12 * 7') -> 84
lookup_capital('france') -> Paris
No API key set yet — skipping the live JSON extraction and function-calling calls.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No API key set yet — skipping this API call.
✅ Success! You can validate structured output and call tools.
```

With a key set, the setup line reads `Free API key found: True`, and you also see the raw JSON reply, its validation, and a function-call step in place of the skip message.

## What just happened

You wrote a tiny **JSON schema** and a **validation** function, and checked that a valid reply passes while a reply with a missing field fails. You defined two **tools** — a calculator and a capital lookup — and checked them directly. With a key, you saw the model reply with JSON, which your code **parsed** and **validated**; and you saw **function calling**: the model returned `{"tool": ..., "arguments": ...}`, your program ran the tool, and the result could go back into the conversation.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as prompt, prompt template, structured output's cousin chat AI, and temperature) keep the meanings they had there.

- **structured output** — asking a model to reply in a fixed, machine-readable format (such as JSON) so a program can use the answer.
- **JSON** — a common text format for data: names in double quotes, colons, values, commas, and curly braces, like {"day": "Saturday"}.
- **JSON schema** — a description of the fields and types a JSON answer must have.
- **parsing** — turning text such as a JSON string into program values (a Python dictionary) that your code can use.
- **validation** — checking that parsed data has every required field and the right type.
- **function calling (tool calling)** — letting a model ask your program to run a function (a tool): the model returns a tool name and arguments, your program runs it, and returns the result.
- **tool** — a function your program lets the model call (for example a calculator or a lookup).

## Theory in plain words

### Why structured output?

A chat reply is text for a human. A program needs data it can trust: fields with names, the right types, nothing missing. **Structured output** asks the model to reply in a fixed format — usually **JSON** — so your code can **parse** it (turn the text into a Python dictionary) and **validate** it (check the fields and types against a **JSON schema**).

The model is still predicting tokens: the prompt's description of the schema makes JSON-shaped continuations the most likely ones (some APIs even constrain decoding so only valid JSON can be produced). Either way, a program should validate: models occasionally return something unexpected.

### Function calling: letting the model ask for help

A model cannot do arithmetic reliably or look things up. **Function calling** (also called **tool calling**) fixes that by letting the model ask your program to run a **tool**:

1. You describe the tools in the prompt — each tool's name, what it does, and what arguments it takes (its JSON schema).
2. The model replies with a JSON object: `{"tool": "calculator", "arguments": {"expression": "12 * 7"}}` — or `{"answer": "..."}` if it can answer directly.
3. Your program parses the JSON, looks up the tool, runs it with those arguments, and gets a result.
4. The result goes back into the context — the model can now use it in a final answer (or call another tool).

Real APIs expose this as a native feature; doing it with plain JSON follows exactly the same loop. Lesson 14 builds an **agent** by repeating it.

### Real vs Toy

| | This toy (Lesson 12) | Real systems |
|---|---|---|
| Tools | a calculator and a tiny lookup table | databases, search, calendars, payment APIs |
| JSON checking | one small validation function | schema libraries and strict validators |
| The loop | ask → JSON → run tool → result | the same loop, with authentication and safety checks |

The pattern — describe tools, get JSON, validate, run, return the result — is identical at every scale.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: add a required field to the schema, add a third tool, and ask for a different schema. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
