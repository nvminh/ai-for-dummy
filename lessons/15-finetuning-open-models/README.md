# Lesson 15 — When to fine-tune / run open models (Ollama)

Most needs are met by a clear prompt or by RAG. **Fine-tuning** is for teaching a model a behavior or style from many examples — and **open-weights models** (models anyone can download) can run **locally** with a local model runtime like **Ollama** (a free program that runs models on your own computer). In this lesson you'll use a plain decision guide (prompt → RAG → fine-tune → local) and try a local model if you have Ollama installed.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/15-finetuning-open-models/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/15-finetuning-open-models/exercises.ipynb)

> **The one idea:** try prompting first, then RAG for facts, then fine-tuning for behavior at scale — and run an open-weights model locally when data must stay on your machine.

## What you'll do

- Use a small **decision guide** function to choose between prompting, RAG, fine-tuning, and a local model (key-free).
- Optionally try a local **open-weights model** with **Ollama** — and compare its reply with the free API.
- Learn the vocabulary: fine-tuning, **LoRA** (training small extra weights instead of all of them), **quantization** (storing weights in fewer bits), open-weights and closed models, and a local runtime.

**This lesson calls a free LLM API** (Google AI Studio / Gemini). You need a free key: see **Free API key** in the repository README, or run the notebook's setup cell — it prints friendly instructions when the key is missing. No API key is needed to follow the key-free parts.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — the helper uses only the Python standard library. Using the local model is optional and needs Ollama installed on your own machine.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/15-finetuning-open-models/lesson.ipynb`. Set your free key first (see [Free API key](../../README.md#free-api-key-parts-3-and-4)) and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 15's local Ollama hands-on needs Ollama on your computer and its API comparison needs a key, so it runs in Google Colab (for the API part) or local Python — not in JupyterLite.

### Trying the local model (optional)

Ollama is a free program that runs open-weights models on your own computer:

1. Install it from https://ollama.com/download.
2. Pull a small model once: `ollama pull llama3.2` (a few GB — this is the download; it needs a few GB of free RAM).
3. Run the notebook — the Ollama cell detects the local server at `http://localhost:11434` and sends the same prompt it sends to the free API.

Without Ollama (or on Colab, where nothing runs on *your* computer), the cell prints setup instructions instead.

## You should see

Without Ollama and without an API key, the notebook prints:

```text
Helper ready. Free API key found: False
prompting: try a clear prompt first
RAG: retrieve from your documents and put them in the prompt
prompting: describe the style and give examples
fine-tuning: train on many examples of the task
run an open-weights model locally (for example with Ollama)
Ollama is not running on this machine (that's fine!). To try it:
  1. Install Ollama from https://ollama.com/download (free)
  2. Pull a small open model:  ollama pull llama3.2
  3. Run this cell again.
No API key set yet — skipping the free-API reply for comparison.
No GEMINI_API_KEY found. Get a free key at https://aistudio.google.com/apikey, then set it in Colab Secrets (the key icon in Colab's left sidebar — add a secret named GEMINI_API_KEY) or, locally, run: export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env file). Never paste your key into a notebook cell or commit it to a repository.
No Ollama running — skipping this local-model call.
✅ Success! You can choose the right approach.
```

With a key the setup line reads `Free API key found: True` and a `Free API -> ...` reply appears; with Ollama running, a `Local (Ollama) -> ...` reply appears instead of the setup instructions.

## What just happened

You used a decision guide: **prompting** first (describe the style, give examples), **RAG** when the model needs your documents, **fine-tuning** when a behavior must be learned from many examples, and a **local** **open-weights model** when data must stay on your machine. The Ollama cell showed how a local model is just another HTTP endpoint: if it is running, the same prompt goes to your own computer instead of a cloud API.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as parameters (weights), gradient descent, prompt, and retrieval-augmented generation (RAG)) keep the meanings they had there.

- **fine-tuning** — continuing to train a model on many examples of your own task so it learns that task or style better.
- **LoRA** — a fine-tuning trick that trains a small set of adapter weights instead of all of the model's weights, making fine-tuning much cheaper.
- **quantization** — storing a model's weights in fewer bits (smaller numbers) so it takes less memory and runs faster, with a small quality cost.
- **open-weights model** — a model whose weights are published so anyone can download and run it.
- **closed model** — a model you can only use through a company's API or app; you cannot download its weights.
- **local model runtime (Ollama)** — a program that downloads an open-weights model and runs it on your own computer (Ollama is a popular example).

## Theory in plain words

### The decision order: prompt → RAG → fine-tune

Before fine-tuning anything, climb the ladder from cheapest to most involved:

1. **Prompting** — a clear prompt with a task, context, format, and examples (Lessons 01 and 11). Try this first; it solves most needs.
2. **RAG** — the model needs *your documents or fresh facts* (Lesson 13). Retrieval adds knowledge; fine-tuning is poor at that.
3. **Fine-tuning** — the task is done many times and prompting is not enough: the model needs a *behavior or style* learned from many examples (formatting, classification, a tone, a domain language).
4. **Run locally** — the model must work offline, or data must stay on your machine: use an **open-weights model** with a local runtime like **Ollama**.

### What fine-tuning changes — and what it does not

Fine-tuning continues training (gradient descent, Lesson 06) on your examples, so the model's **parameters** move toward your task. It is good at teaching **style and behavior** ("always answer in this JSON shape", "classify tickets like these"). It is a poor way to add **facts** — the model may learn them loosely or not at all — and it needs a lot of quality examples. For facts, use RAG.

**LoRA** makes fine-tuning cheaper: instead of updating all the weights, it trains a small set of extra **adapter** weights next to them (often a tiny fraction of the model). **Quantization** makes a trained model smaller: weights are stored in fewer bits — roughly "rounding" each number to a coarser scale — so the model takes less memory and runs faster, with a small quality cost.

### Open or closed? Local or hosted?

A **closed model** is used only through its company's API or app; you never see its weights. An **open-weights model** can be downloaded and run locally with a **local model runtime** like **Ollama** — no data leaves your computer, no API key, no network needed at run time, but your computer does the work (a small model needs a few GB of RAM).

### Real vs Toy

| | This lesson (toy) | Real practice |
|---|---|---|
| Decision guide | a small function with 4 flags | the same prompt → RAG → fine-tune reasoning at project scale |
| Local model | a small Ollama model | larger open-weights models on your own hardware |
| Fine-tuning | concept + decision guide | LoRA on a GPU with many labelled examples |

The decision order is the same at any scale: start cheap (prompt), add retrieval for facts, fine-tune for behavior at volume, and go local when you must.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: apply the decision guide to scenarios, try a different local model or prompt, and compare the same prompt on the free API versus the local model. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).
