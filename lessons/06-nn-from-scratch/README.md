# Lesson 06 — A neural network from scratch (digits)

**Neural networks** stack layers of neurons so the network can learn patterns no single neuron can. In this lesson you'll build a two-layer **multilayer perceptron** (a network with a **hidden layer** — a layer of neurons whose features it learns by itself — between input and output) in plain numpy, train it on 8×8 pictures of handwritten digits, and see **gradient descent** (nudging every weight toward less loss) and **backpropagation** (working backwards to find each weight's share of the error) learn from examples.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/06-nn-from-scratch/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/06-nn-from-scratch/exercises.ipynb)

> **The one idea:** training a neural network means reducing its **loss** by nudging all the weights with gradient descent, and backpropagation finds each weight's share of the error.

## What you'll do

- Build a two-layer network in numpy: 64 pixels → 32 hidden neurons → 10 digit scores.
- Train it with gradient descent and backpropagation on the bundled digits dataset.
- Watch the train and test accuracy climb over epochs — and learn what a **loss** (how wrong the predictions are), a **batch** (a small group of examples), and a **learning rate** (the step size) are.
- Meet hidden layers, **cross-entropy** (the classification loss), **regularization**, and **dropout** (randomly ignoring some neurons while training).

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — numpy and scikit-learn are already preinstalled in Colab.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/06-nn-from-scratch/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 06 uses only numpy and scikit-learn's bundled digits data, so it is also compatible with the no-account JupyterLite browser environment (numpy and scikit-learn are available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
Training images: 1437 | Test images: 360
Each image: 64 pixels (an 8x8 grid)
Before training, test accuracy: 0.014
Epoch  1: train accuracy=0.850 test accuracy=0.828
Epoch  5: train accuracy=0.964 test accuracy=0.944
Epoch 10: train accuracy=0.989 test accuracy=0.961
Epoch 15: train accuracy=0.994 test accuracy=0.958
Epoch 20: train accuracy=0.998 test accuracy=0.953
Epoch  1: train accuracy=0.850 test accuracy=0.828
Epoch  5: train accuracy=0.964 test accuracy=0.944
Epoch 10: train accuracy=0.989 test accuracy=0.961
Epoch 15: train accuracy=0.994 test accuracy=0.958
Epoch 20: train accuracy=0.998 test accuracy=0.953
Test accuracy: 0.953
✅ Success! Your network learned to read digits.
```

(The Tweak cell re-trains from fresh weights and prints the epoch lines again until you change `LEARNING_RATE`.)

Before training the test accuracy is near chance (0.014); by epoch 10 it reaches 0.961. Notice that training accuracy ends slightly higher than test accuracy (0.998 vs 0.953) — the overfitting gap from Lesson 03.

## What just happened

You built a real **neural network** — a **multilayer perceptron** — and trained it from scratch. The **forward pass** turned pixels into 10 probabilities. **Cross-entropy** measured how wrong they were. **Backpropagation** worked backwards to find each weight's share of the error, and **gradient descent** nudged every weight a little to lower the loss. Doing that over batches, for several **epochs**, brought the test accuracy from near zero to 95%.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as model, accuracy, overfitting, regularization, weight, bias, ReLU, and learning rate) keep the meanings they had there.

- **neural network** — a model made of layers of connected neurons that learns patterns from examples (introduced in Lesson 05).
- **multilayer perceptron (MLP)** — a neural network with one or more hidden layers of neurons between the input layer and the output layer.
- **layer** — a row of neurons that reads the same inputs and passes its outputs on to the next layer.
- **hidden layer** — a layer between the input and the output whose useful features the network learns by itself.
- **forward pass** — running inputs through the network's layers to produce an output.
- **loss function** — the formula that turns how wrong the predictions are into one number that training tries to minimize.
- **cross-entropy** — the loss function commonly used for classification: it grows large when the correct class gets a low probability.
- **gradient descent** — the learning method that repeatedly nudges every weight a little in the direction that lowers the loss.
- **backpropagation** — working backwards from the loss through the layers to find how much each weight contributed to the error.
- **epoch** — one full pass through the whole training set.
- **batch** — a small group of training examples processed together before one weight update (also called a mini-batch).
- **learning rate** — the size of each weight adjustment step (introduced in Lesson 05).
- **regularization** — techniques that keep a model simpler or penalize complexity so it does not memorize the training examples (introduced in Lesson 03).
- **dropout** — a regularization trick that randomly ignores some neurons during each training step so the network cannot rely on any single one.
- **hyperparameters** — a setting a human chooses before training (such as the learning rate or the number of epochs) rather than one learned from data (introduced in Lesson 05).
- **softmax** — the function that turns a layer's scores into probabilities that add up to 1.

## Theory in plain words

### The network: layers of neurons

Our network has three layers:

1. an **input layer** of 64 numbers (the 8×8 pixels),
2. a **hidden layer** of 32 neurons, each with 64 weights (one per pixel) and a bias, using the **ReLU** activation from Lesson 05,
3. an **output layer** of 10 scores — one per digit — turned into probabilities by **softmax**.

The forward pass is just matrix multiplications and activations: `pixels → hidden layer (ReLU) → output scores (softmax) → probabilities`.

### What is the loss?

For each training image we want the probability of the *correct* digit to be high. **Cross-entropy** measures how wrong that probability is: if the correct digit gets probability 0.9 the loss is tiny; if it gets 0.01 the loss is large. The average cross-entropy over a batch is the **loss** — one number the training tries to make smaller.

### How does the network learn? Gradient descent and backpropagation

**Gradient descent** is like walking downhill on a foggy hill: feel which way makes the loss go down, then take a small step that way. Every weight (and bias) is nudged a little in the direction that lowers the loss. The **learning rate** is the step size.

How do we know which direction lowers the loss for each of the thousands of weights? **Backpropagation**: start at the error at the output and work backwards through the layers, splitting the blame. How much did each output weight contribute to the wrong answer? And through those, how much did the hidden layer? The same small calculation repeats layer by layer, backwards — no calculus needed to see the idea: every weight gets its share of the error and is nudged to reduce it.

We update after every small **batch** of 32 images rather than the whole dataset at once. One full pass through all training images is an **epoch**.

### Why do hidden layers help?

Each hidden neuron learns its own combination of pixel weights — simple features like "pixels in this corner" — and the output layer combines those features into digit scores. Because ReLU bends the math, layers of neurons can represent much more complicated boundaries than one neuron or one straight line. (Remember XOR from Lesson 05? Two hidden neurons solved it; this is the same idea at a bigger scale.)

### Training, overfitting, and regularization

Watch the printed numbers: training accuracy climbs higher than test accuracy (0.998 vs 0.953 by epoch 20). That gap is the **overfitting** from Lesson 03. Two tools help: **regularization** (penalize complexity) and **dropout** (randomly ignore some neurons during each training step so the network cannot lean on any single one). You'll try both in the exercises.

### Real vs Toy

| | This toy (Lesson 06) | Real deep learning |
|---|---|---|
| Size | 2 layers, 32 hidden neurons, ~2,400 parameters | dozens of layers, billions of parameters |
| Inputs | 8×8 grayscale digits | images, text, audio — millions of examples |
| Training | numpy on a CPU for under a second | GPUs/TPUs for days |
| Learning | forward → loss → backpropagation → update | exactly the same loop, done by a framework (Lesson 07) |

The loop is the same at every scale: predict, measure the loss, work backwards, nudge the weights.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: change the hidden layer size, try a learning rate that is too big, and add dropout. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

In Lesson 07 you'll build the same network in PyTorch — and let the framework do the backpropagation for you.
