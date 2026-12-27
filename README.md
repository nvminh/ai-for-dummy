# AI for Dummy

An example-first course that takes you from "I've heard of AI" to "I understand how it works — and I can build with it."

Every lesson is one small thing you run first and understand second. No math beyond everyday arithmetic. No API keys and no GPU are needed for the first three parts — just a browser (Google Colab) or Python 3 with the course requirements.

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
| 10 — How an LLM predicts the next token | ★ | planned |
| 11 — Prompting patterns (zero-shot, few-shot, chain-of-thought) | ★ | planned |
| 12 — Structured output & function calling | ★ | planned |
| 13 — RAG: chat with your own documents | ★ | planned |
| 14 — A tiny agent | ○ | planned |
| 15 — When to fine-tune / run open models (Ollama) | ○ | planned |

### Part 4 — Build & Be Safe

| Lesson | Type | Status |
|---|---|---|
| 16 — Hallucination & how to verify | ★ | planned |
| 17 — Bias, privacy, cost | ○ | planned |
| 18 — Capstone: build and share | ★ | planned |

*(Part 3 and later lessons use a free LLM API key — stored in Colab Secrets or a local `.env`, never committed to the repo.)*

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

Validate every lesson notebook and the glossary structure with one command:

```bash
pip install -r requirements-dev.txt
python scripts/validate.py
```
