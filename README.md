# AI for Dummy

An example-first course that takes you from "I've heard of AI" to "I understand how it works — and I can build with it."

Every lesson is one small thing you run first and understand second. No math beyond everyday arithmetic. Parts 0–2 need no API keys and no GPU — just a browser (Google Colab) or Python 3 with the course requirements. Parts 3–4 use a free API key.

**Start here → [Lesson 00 — Hello, AI](lessons/00-hello-ai/README.md)** (published)

**Look up any term → [GLOSSARY.md](GLOSSARY.md)**

---

## How the course works

Every lesson follows the same five-step rhythm:

**RUN → SEE → TWEAK → NAME IT → UNDERSTAND**

- **RUN** — the example, ready to execute
- **SEE** — what the output means
- **TWEAK** — change one thing and watch what happens
- **NAME IT** — the plain-language name for what just happened
- **UNDERSTAND** — *Concepts & Definitions* (every term in one sentence), *Theory in plain words* (how and why it works, from a basic perspective), and *Real vs Toy* (what real systems add beyond the simplified version)

**Coverage is exhaustive, presentation is basic:** every model and theory the course touches gets explained — nothing is left as magic — always through intuition, analogies, and everyday arithmetic.

## Three doors: how to run a lesson

| Door | What you need | How |
|---|---|---|
| **Google Colab** (free online) | A Google account + a browser | Click the "Open in Colab" badge in any lesson README, then **Runtime → Run all** |
| **JupyterLite** (free, no account) | A browser | Zero-account tab for Parts 0–2 except the PyTorch lessons (07–08), which run in Colab or local Python. *(The hosted site is planned for a later change; lessons using libraries available in Pyodide — standard library, numpy, scikit-learn — are kept JupyterLite-compatible with bundled or generated data: no network, no keys. Lesson 08 downloads a small pretrained model at runtime.)* |
| **Local** | Python 3 | From the repo root: `pip install -r requirements.txt` (plus `-r requirements-torch.txt` for Lessons 07–08), then run `jupyter lab` and open the lesson notebook |

## Free API key (Parts 3 and 4)

Parts 0–2 need no accounts or keys beyond your browser. Lessons 10–16 and 18 call a free-tier LLM API (Google AI Studio / Gemini) from code:

1. Create a free API key at https://aistudio.google.com/apikey — no payment details needed.
2. **In Google Colab:** click the key icon in the left sidebar, add a secret named `GEMINI_API_KEY`, and paste your key as its value.
   **Locally:** set the environment variable `GEMINI_API_KEY`, or put `GEMINI_API_KEY=your-key` in a `.env` file at the repo root (it is git-ignored).
3. Run the notebook's setup cell — it prints whether a key was found.

Never paste your key into a notebook cell and never commit it. Without a key, Part 3 notebooks still run their key-free parts and print friendly setup instructions. Free tiers have rate limits; if you hit one, wait a moment and try again.

## Course map

★ = core path (13 lessons) · ○ = optional extra

### Part 0 — Hello, AI

| Lesson | Type | Status |
|---|---|---|
| [00 — Hello, AI: build a next-word predictor in pure Python](lessons/00-hello-ai/README.md) | ★ | **published** |
| [01 — Using a chat AI well (browser only, no code)](lessons/01-chat-ai/README.md) | ○ | **published** |

### Part 1 — Classical ML

| Lesson | Type | Status |
|---|---|---|
| [02 — A machine that learns from examples (first classifier)](lessons/02-first-classifier/README.md) | ★ | **published** |
| [03 — Overfitting: passing the test, failing real life](lessons/03-overfitting/README.md) | ○ | **published** |
| [04 — Why accuracy lies (evaluation)](lessons/04-evaluation/README.md) | ★ | **published** |

### Part 2 — Neural Nets & Deep Learning

| Lesson | Type | Status |
|---|---|---|
| [05 — A neuron by hand](lessons/05-neuron-by-hand/README.md) | ★ | **published** |
| [06 — A neural network from scratch (digits)](lessons/06-nn-from-scratch/README.md) | ★ | **published** |
| [07 — The same network in PyTorch](lessons/07-pytorch/README.md) | ★ | **published** |
| [08 — Transfer learning: a giant model in 10 lines](lessons/08-transfer-learning/README.md) | ○ | **published** |
| [09 — Embeddings: meaning as numbers](lessons/09-embeddings/README.md) | ★ | **published** |

### Part 3 — Language Models & Building

| Lesson | Type | Status |
|---|---|---|
| [10 — How an LLM predicts the next token](lessons/10-next-token/README.md) | ★ | **published** |
| [11 — Prompting patterns (zero-shot, few-shot, chain-of-thought)](lessons/11-prompting-patterns/README.md) | ★ | **published** |
| [12 — Structured output & function calling](lessons/12-structured-output/README.md) | ★ | **published** |
| [13 — RAG: chat with your own documents](lessons/13-rag/README.md) | ★ | **published** |
| [14 — A tiny agent](lessons/14-agent/README.md) | ○ | **published** |
| [15 — When to fine-tune / run open models (Ollama)](lessons/15-finetuning-open-models/README.md) | ○ | **published** |

### Part 4 — Build & Be Safe

| Lesson | Type | Status |
|---|---|---|
| [16 — Hallucination & how to verify](lessons/16-hallucination/README.md) | ★ | **published** |
| [17 — Bias, privacy, cost](lessons/17-bias-privacy-cost/README.md) | ○ | **published** |
| [18 — Capstone: build and share](lessons/18-capstone/README.md) | ★ | **published** |

*(Part 3 and later lessons use a free LLM API key — stored in Colab Secrets or a local `.env`, never committed to the repo. The Lesson 18 capstone's optional Gradio user interface needs one install line: `%pip install -q gradio` in Colab, or `pip install gradio` locally.)*

**All lessons 00–18 are published.**

## What you will understand: models & theories per part

All of these are covered from a basic perspective — definition, everyday analogy, step-by-step mechanism, everyday arithmetic, and a Real-vs-Toy note.

### Part 0 — Hello, AI
next-word prediction; counting-based probability; greedy vs random choice; language model; tokens; chat AI; prompt engineering; context window; few-shot examples; chain-of-thought; instruction tuning; temperature; hallucination

### Part 1 — Classical ML
AI vs ML vs deep learning; supervised, unsupervised, reinforcement learning; data, features, labels; linear regression; logistic regression; k-nearest neighbors; decision tree & random forest; naive Bayes; k-means; SVM; loss/error; overfitting & underfitting; train/test split; accuracy, precision, recall, F1, confusion matrix

### Part 2 — Neural Nets & Deep Learning
neuron/perceptron; weights, bias, activation; multilayer perceptron; loss; gradient descent; backpropagation; learning rate; epochs & batches; regularization/dropout; CNN; RNN/LSTM; embeddings; autoencoder; GAN; diffusion; parameters vs hyperparameters

### Part 3 — Language Models & Building
tokens & tokenization (BPE intuition); token embeddings; positional encoding; attention (Q/K/V intuition); transformer; pre-training; instruction tuning (SFT); alignment (RLHF/DPO intuition); sampling (greedy, temperature, top-k, top-p); context window; prompting patterns; structured output & function calling; RAG & vector similarity search; fine-tuning (LoRA intuition); quantization; open vs closed models; agents & tools; multimodal models

### Part 4 — Build & Be Safe
hallucination; evals & benchmarks; bias & fairness; privacy; cost & compute; guardrails/safety; model cards

## For maintainers

Validate every lesson notebook and the glossary structure with one command (Part 3 notebooks skip their API calls when `GEMINI_API_KEY` is not set, so validation needs no key):

```bash
pip install -r requirements-dev.txt
python scripts/validate.py
```
