## Context

See `proposal.md` — Why. Lessons 00–01 are published; Part 1 (`add-part-1-classical-ml`, sequenced before this change) brings `numpy`, `scikit-learn`, `matplotlib` into `requirements.txt` and amends `course-structure` so foundational lessons may use bundled libraries and so the PyTorch lessons (07–08) run in Colab or local Python while Lesson 08 may download a small pretrained model and dataset. Part 2 lessons 05–09 are 05 ★, 06 ★, 07 ★, 08 ○, 09 ★.

## Goals / Non-Goals

**Goals:**
- Deliver five lessons that move from one neuron → a network from scratch → the same network in PyTorch → pretrained image transfer → embeddings.
- Satisfy the Part 2 coverage map: neuron/perceptron, weights, bias, activation, multilayer perceptron, loss, gradient descent, backpropagation, learning rate, epochs & batches, regularization/dropout, CNN, RNN/LSTM, embeddings, autoencoder, GAN, diffusion, parameters vs hyperparameters.
- Keep Lessons 05, 06, 09 runnable in Colab, locally, and in JupyterLite/Pyodide; keep 07–08 CPU-only, key-free, runnable in Colab or locally with `requirements-torch.txt`.

**Non-Goals:**
- GPU training, large models, deep-learning research architectures, calculus derivations, or training anything that takes more than about a minute on a CPU.
- Hosting JupyterLite or publishing pretrained models.

## Decisions

### 1. Lesson plan and coverage distribution

| Lesson | Slug | Hands-on example | Concepts & definitions introduced |
|---|---|---|---|
| 05 ★ | `05-neuron-by-hand` | numpy neuron: hand-set weights for AND/OR; XOR impossible with one neuron; tiny weight-adjusting learning loop | artificial neuron (perceptron), weight, bias, activation function, step function, sigmoid, ReLU, loss, learning rate, parameters, hyperparameters |
| 06 ★ | `06-nn-from-scratch` | numpy two-layer MLP (64 → hidden → 10) trained on bundled 8×8 digits; backprop + mini-batch gradient descent | neural network, multilayer perceptron (MLP), layer, hidden layer, forward pass, loss function, cross-entropy, gradient descent, backpropagation, epoch, batch, learning rate, regularization, dropout, hyperparameter |
| 07 ★ | `07-pytorch` | same MLP in PyTorch (`nn.Module`, `DataLoader`, optimizer, training loop) on the same digits data | tensor, PyTorch, automatic differentiation (autograd), nn.Module, optimizer, DataLoader, device (CPU/GPU) |
| 08 ○ | `08-transfer-learning` | small pretrained torchvision CNN (e.g. MobileNetV3 or ResNet18): freeze features, train a new head on a small image subset | convolutional neural network (CNN), convolution, filter (kernel), pooling, pretrained model, transfer learning, feature extraction, fine-tuning, frozen layers |
| 09 ★ | `09-embeddings` | co-occurrence + SVD word embeddings from a bundled original passage; cosine similarity and nearest neighbors | embedding, vector, cosine similarity, dimension, dimensionality reduction (SVD), RNN, LSTM, autoencoder, GAN, diffusion |

### 2. Data, runtime, dependencies

- **Digits data:** `sklearn.datasets.load_digits` (8×8, 1,797 samples, bundled with scikit-learn — no download) for Lessons 06 and 07.
- **Lesson 08 downloads:** a small torchvision pretrained model and a small image dataset subset (e.g. FashionMNIST/CIFAR-10 subset) — the single allowed runtime download per the Part 1 `course-structure` amendment. The README states the first-run internet need and approximate download size.
- **Lesson 09 text:** an original ~300–500 word bundled passage (written for the course); numpy + `sklearn.decomposition.TruncatedSVD`; fixed seed.
- **Requirements:** new `requirements-torch.txt` with `torch` and `torchvision` (Colab preinstalls both; local learners install it for 07–08); `requirements-dev.txt` includes `-r requirements.txt` and `-r requirements-torch.txt` so the validator can execute 07–08 on CPU. Lessons 05, 06, 09 need only numpy/scikit-learn.
- **Determinism and assertions:** fixed numpy/torch seeds; Lessons 05/06/09 assert exact printed values; Lessons 06/07/08 assert an accuracy floor (with margin below the verified run, e.g. ≥ 90% for the digits MLP) plus the success marker. Expected outputs are recorded in each README's "You should see".
- **Training size:** Lessons 06–08 are sized to finish in under about a minute each on a CPU (small data, two-layer nets, few epochs; for 08 only the new head trains by default).

### 3. Theory presentation

- Each lesson's "Theory in plain words" explains the mechanism step by step with analogies and at most everyday arithmetic: weighted sum and XOR (05); forward pass, loss, backpropagation intuition ("working backwards to see each weight's share of the error"), gradient descent, epochs/batches, learning rate, regularization/dropout (06); the mapping of Lesson 06 to PyTorch and the five-step training loop (07); convolution/pooling, pretrained features, feature extraction vs fine-tuning (08); vectors, cosine similarity, and one plain paragraph each for RNN/LSTM, autoencoder, GAN and diffusion (09).
- Every lesson includes a "Real vs Toy" note (e.g. single neuron vs real networks; numpy toy net vs framework; small digit nets vs real image models; co-occurrence embeddings vs learned token embeddings).

### 4. Dependencies and sequencing

- Part 2 has no `course-structure` delta of its own: the PyTorch-lesson and Lesson 08 download rules were included in Part 1's modified requirement. Apply/archive order is Part 1 → Part 2 → Part 3 → Part 4.
- Lesson folders, README contract, glossary additions, and course-map status updates follow the established pattern; the root `README.md` marks 05–09 published and `GLOSSARY.md` gains the new terms in alphabetical order.

## Risks / Trade-offs

- **PyTorch install size locally (~hundreds of MB)** → kept out of `requirements.txt`; separate `requirements-torch.txt`; Colab users need nothing.
- **Lesson 08 needs internet for weights/dataset** → documented in README; spec allows this one download; validator caches torchvision weights after the first run.
- **Numerical drift across library versions** → accuracy-floor assertions with margin + fixed seeds; validator failure signals a deliberate expected-value update.
- **CPU training time in validation** → small data/nets; Lesson 08 trains only a new head by default; Lesson 06's numpy backprop uses vectorized numpy.
- **XOR shows a limitation early** → framed as the "why more neurons exist" motivation, not a dead end; Lesson 06 immediately follows with layers.
- **Beginners overwhelmed by from-scratch backprop** → Lesson 07 shows the framework does the same thing in ~15 lines; 06's code is kept short and commented step by step.

## Migration Plan

Greenfield addition (after Part 1). Rollback: delete `lessons/05…09` folders, `requirements-torch.txt`, and revert `requirements-dev.txt`, `README.md`, `GLOSSARY.md`.

## Open Questions

- Exact Lesson 08 dataset subset size and pretrained model choice — verify CPU time and download size during authoring.
- Exact accuracy floors and expected strings — captured from the verified run.
