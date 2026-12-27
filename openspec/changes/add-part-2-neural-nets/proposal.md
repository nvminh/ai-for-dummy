## Why

Part 2 (Neural Nets & Deep Learning) takes learners from a single artificial neuron to the main deep-learning model families and embeddings — the bridge from classical ML (Part 1) to modern language models (Part 3). It delivers five roadmap lessons: **05 "A neuron by hand"** (★), **06 "A neural network from scratch (digits)"** (★), **07 "The same network in PyTorch"** (★), **08 "Transfer learning: a giant model in 10 lines"** (○), and **09 "Embeddings: meaning as numbers"** (★).

## What Changes

- Add **Lesson 05 — A neuron by hand**: build one neuron in numpy (weights, bias, activation), show why one neuron cannot solve XOR, and see a weight-adjusting learning loop.
- Add **Lesson 06 — A neural network from scratch**: train a small multilayer perceptron in numpy on the bundled 8×8 digits dataset; learn loss, gradient descent, backpropagation, epochs, batches, learning rate, regularization and dropout.
- Add **Lesson 07 — The same network in PyTorch**: rebuild the same network with PyTorch — tensors, autograd, `nn.Module`, optimizer, training loop; runs CPU-only in Colab (PyTorch preinstalled) or locally with torch installed.
- Add **Lesson 08 — Transfer learning: a giant model in 10 lines** (○): reuse a small pretrained image model (torchvision), freeze its feature layers and train a new head on a small image subset; learn CNN/convolution/pooling, feature extraction and fine-tuning. The one lesson allowed to download a small public pretrained model and image dataset at runtime.
- Add **Lesson 09 — Embeddings: meaning as numbers**: build word embeddings from a bundled text with co-occurrence + SVD, compute cosine similarity, and meet RNN/LSTM, autoencoders, GANs and diffusion in plain words.
- Update root `README.md` (mark 05–09 published) and `GLOSSARY.md` (new terms); add `requirements-torch.txt` (`torch`, `torchvision`) and include it in the validation environment so the validator can execute Lessons 07–08.

## Capabilities

### New Capabilities
- `lesson-05-neuron-by-hand`: Lesson 05 — single objective, numpy neuron example (AND/OR + XOR limit + learning loop), five-step flow, definitions (perceptron/neuron, weight, bias, activation, loss, learning rate, parameters vs hyperparameters), basic-perspective theory, exercises, success check.
- `lesson-06-nn-from-scratch`: Lesson 06 — single objective, numpy MLP trained on bundled digits, five-step flow, definitions (MLP, layers, forward pass, loss, gradient descent, backpropagation, epochs, batches, regularization, dropout), basic-perspective theory, exercises, success check.
- `lesson-07-pytorch`: Lesson 07 — single objective, the same network in PyTorch on the same bundled data, five-step flow, definitions (tensor, PyTorch, autograd, nn.Module, optimizer, DataLoader), basic-perspective theory, exercises, success check.
- `lesson-08-transfer-learning`: Lesson 08 — single objective, pretrained image model adapted to a small new task, five-step flow, definitions (CNN, convolution, filter, pooling, pretrained model, transfer learning, feature extraction, fine-tuning, frozen layers), basic-perspective theory, exercises, success check.
- `lesson-09-embeddings`: Lesson 09 — single objective, co-occurrence + SVD embeddings on a bundled text with cosine similarity, five-step flow, definitions (embedding, vector, cosine similarity, dimensionality reduction, plus RNN/LSTM, autoencoder, GAN, diffusion), basic-perspective theory, exercises, success check.

### Modified Capabilities
<!-- None: the Part 2 runtime rules (PyTorch lessons run in Colab/local Python; Lesson 08's allowed pretrained-model download) are carried in the `course-structure` requirement modified by `add-part-1-classical-ml`. -->

## Impact

- New files: `lessons/05-neuron-by-hand/`, `lessons/06-nn-from-scratch/`, `lessons/07-pytorch/`, `lessons/08-transfer-learning/`, `lessons/09-embeddings/` — each with `README.md`, `lesson.ipynb`, `exercises.ipynb`, `solutions.ipynb`; new `requirements-torch.txt`.
- Updated files: `README.md` (course map), `GLOSSARY.md`, `requirements-dev.txt` (includes torch/torchvision for validation).
- New learner dependencies: `numpy` (already from Part 1); `torch` and `torchvision` for Lessons 07–08 (preinstalled in Colab, `requirements-torch.txt` locally). No API keys, no GPU required. Lesson 08 needs network on first run to download a small pretrained model and image subset.
- Depends on `add-part-1-classical-ml`'s `course-structure` amendment for the formal runtime rules; sequencing is part-ordered (1 → 2 → 3 → 4).
