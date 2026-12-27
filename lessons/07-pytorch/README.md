# Lesson 07 — The same network in PyTorch

In Lesson 06 you built a neural network from scratch with numpy. Now you'll build the **same network** with **PyTorch** — a real deep-learning library — and learn how **tensors** (arrays that can track gradients), **autograd** (automatic differentiation — PyTorch computes the gradients for you), and an **optimizer** (the object that applies the weight update) do the math you wrote by hand.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/07-pytorch/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/07-pytorch/exercises.ipynb)

> **The one idea:** PyTorch automates the backpropagation and weight-update steps through autograd and an optimizer, while the training-loop structure stays the same.

## What you'll do

- Rebuild the Lesson 06 network in PyTorch: 64 inputs → 32 hidden neurons → 10 outputs.
- Let **autograd** compute the gradients (`loss.backward()`) and an **optimizer** update the weights (`optimizer.step()`).
- Learn the five-step training loop, **nn.Module** (the base class for a model), **DataLoader** (serves shuffled batches), and **device** (CPU or GPU).
- Compare the accuracy with your from-scratch network.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — PyTorch is already preinstalled in Colab.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt -r requirements-torch.txt
jupyter lab
```

Then open `lessons/07-pytorch/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 07 needs PyTorch, which is not available in the browser-based JupyterLite environment. Run it in Google Colab (recommended) or locally with `requirements-torch.txt`.

## You should see

After running every cell, the notebook prints:

```text
Epoch  1: loss=0.688 test accuracy=0.747
Epoch  5: loss=0.079 test accuracy=0.933
Epoch 10: loss=0.063 test accuracy=0.961
Epoch 15: loss=0.074 test accuracy=0.964
Epoch 20: loss=0.038 test accuracy=0.961
Test accuracy: 0.961
✅ Success! Your PyTorch network learned to read digits.
```

(Your loss numbers may differ slightly on a newer PyTorch version — the accuracy is what matters. The Tweak cell prints its own result until you change the optimizer or learning rate.)

## What just happened

You rebuilt the Lesson 06 network in about fifteen lines and trained it to **0.961** test accuracy — matching your numpy version. Nothing in the math changed: the **forward pass** still runs pixels through a hidden layer with ReLU and an output layer with softmax, the **loss** is still cross-entropy, and **gradient descent** still nudges every weight a little. What changed is that **autograd** now computes the gradients and the **optimizer** applies the update.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as neural network, layer, loss, gradient descent, backpropagation, epoch, batch, and learning rate) keep the meanings they had there.

- **tensor** — a multi-dimensional array of numbers; PyTorch's basic data type, and it can remember how it was computed so gradients can be found.
- **PyTorch** — an open-source Python library for building and training neural networks with tensors and automatic gradients.
- **automatic differentiation (autograd)** — PyTorch's ability to work backwards through a computation and find how much each value affected the loss automatically.
- **nn.Module** — the PyTorch base class for a model: you define its layers in `__init__` and how data flows through them in `forward`.
- **optimizer** — the PyTorch object that updates the model's weights using the gradients (for example SGD or Adam).
- **DataLoader** — a PyTorch helper that hands the training data to the model in shuffled batches.
- **device (CPU/GPU)** — where the tensors and the model live and compute: the processor (CPU) or a graphics card (GPU).

## Theory in plain words

### From Lesson 06 to PyTorch

PyTorch does the same training as Lesson 06 — it just takes over the bookkeeping:

| Lesson 06 (numpy by hand) | PyTorch |
|---|---|
| `W1, b1, W2, b2` arrays | `nn.Linear` layers inside an `nn.Module` |
| your manual `forward()` | `model(x)` calls your `forward()` |
| hand-written backward math | `loss.backward()` — **autograd** |
| `W -= lr * dW` | `optimizer.step()` — the **optimizer** |
| your manual batch loop | the **DataLoader** |
| numpy arrays | **tensors** |

### What is a tensor?

A **tensor** is a multi-dimensional array of numbers — like a numpy array but with a memory. When a tensor is involved in a calculation, PyTorch writes down what happened, so it can later walk backwards through the calculation and find gradients. A tensor can live on a **device**: the CPU or a GPU.

### The five-step training loop

Every PyTorch training loop has the same five steps inside the batch loop:

1. **Forward:** `logits = model(xb)` — make predictions.
2. **Loss:** `loss = loss_fn(logits, yb)` — measure how wrong they are (**cross-entropy**).
3. **Zero gradients:** `optimizer.zero_grad()` — clear the last round's gradients.
4. **Backward:** `loss.backward()` — autograd computes the gradient for every weight (**backpropagation**).
5. **Step:** `optimizer.step()` — the optimizer applies **gradient descent**, nudging every weight.

### What does autograd do?

Backpropagation is a chain of small calculations through the layers. **Autograd** records every operation on tensors and then runs that chain backwards automatically: each operation knows how much a tiny change in its input changes its output, so the effects multiply backwards from the loss to every weight. You never write a backward formula again.

The **optimizer** is the rule for turning gradients into a weight update. Plain **SGD** (stochastic gradient descent) is gradient descent on mini-batches: `weight -= learning_rate × gradient`. **Adam** is a smarter optimizer that adapts the step size per weight. You choose one and hand it the model's parameters.

### Real vs Toy

| | Lesson 06 (numpy) | PyTorch (this lesson) | Real systems |
|---|---|---|---|
| Backpropagation | written by hand | computed by autograd | same |
| Weight updates | hand-written | optimizer | same |
| Devices | CPU | CPU (or GPU) | many GPUs for weeks |
| Model size | 2 layers | 2 layers | billions of parameters |

The network is still tiny — the point is the **loop**. Real models (including the language models in Part 3) use exactly these five steps on much bigger networks and much more data.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: swap the optimizer, try a wider network, and inspect a tensor's gradient by hand. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

In Lesson 08 you'll reuse a giant pretrained network instead of training from scratch.
