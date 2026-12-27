# Lesson 05 — A neuron by hand

A **neural network** is built from small units called **artificial neurons**. In this lesson you'll build one neuron from scratch with plain numpy — set its **weights** (how much each input matters) and **bias** (a threshold that shifts when it switches on) by hand to compute the logic gates AND and OR, see why a single neuron cannot solve XOR (a rule that is 1 only when the two inputs differ), and watch a tiny learning loop adjust the weights on its own.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/05-neuron-by-hand/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/05-neuron-by-hand/exercises.ipynb)

> **The one idea:** a neuron multiplies its inputs by weights, adds a bias, and passes the total through an activation function — and adjusting those weights from examples is how it learns.

## What you'll do

- Build a single **artificial neuron** in numpy and set its **weights** and **bias** by hand to compute AND and OR.
- Find the limit of one neuron: it cannot solve XOR, no matter how you set the weights.
- Watch a small learning loop adjust the weights from examples, controlled by the **learning rate** (how big each adjustment is).
- Meet the activation family — step, **sigmoid** (a smooth S-curve), and **ReLU** (negative numbers become 0) — and the vocabulary: the **loss** (a number for how wrong the guesses are), **parameters** (the numbers a model learns), and **hyperparameters** (settings a human chooses).

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — numpy is already preinstalled in Colab.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt
jupyter lab
```

Then open `lessons/05-neuron-by-hand/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 05 uses only numpy, so it is also compatible with the no-account JupyterLite browser environment (numpy is available in Pyodide). A hosted JupyterLite site is planned for a later change.

## You should see

After running every cell, the notebook prints:

```text
AND (weights 1, 1; bias -1.5):
  0 AND 0 -> 0
  0 AND 1 -> 0
  1 AND 0 -> 0
  1 AND 1 -> 1
OR (weights 1, 1; bias -0.5):
  0 OR  0 -> 0
  0 OR  1 -> 1
  1 OR  0 -> 1
  1 OR  1 -> 1
Best XOR score for one neuron (out of 4): 3
Learned weights: 0.2 0.1 bias: -0.2
  0 AND 0 -> 0
  0 AND 1 -> 0
  1 AND 0 -> 0
  1 AND 1 -> 1
LR=0.1: learned weights 0.2 0.1 bias -0.2
✅ Success! Your neuron works.
```

- The hand-set weights compute AND (only 1,1 → 1) and OR (any 1 → 1).
- The brute-force search finds the best a single neuron can do on XOR: **3 out of 4** — never 4.
- The learning loop ends with weights 0.2 and 0.1 and bias −0.2, and it now computes AND correctly.
- The Tweak cell prints its own result until you change `LEARNING_RATE`.

## What just happened

You built an **artificial neuron**: it multiplies each input by a **weight**, adds a **bias**, and passes the total through an **activation function** (here, a step switch). By hand you chose weights that compute AND and OR.

Then you saw two big lessons. First, **one neuron has a limit**: XOR can't be separated by one straight boundary, so no single neuron gets all four examples right. Second, a neuron can **learn**: the loop nudged the weights after each mistake until the loss dropped to zero and AND came out right.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as model, parameters (weights), prediction, and pattern) keep the meanings they had there.

- **neural network** — a model made of layers of connected neurons that learns patterns from examples.
- **artificial neuron (perceptron)** — a tiny computing unit that multiplies each input by a weight, adds them up with a bias, and passes the total through an activation function.
- **weight** — how much an input matters to a neuron: the number the input is multiplied by.
- **bias** — a number added to the weighted sum that shifts where the neuron switches on (its threshold).
- **activation function** — the rule that turns a neuron's weighted sum into its output (for example, a step or a smooth curve).
- **step function** — an activation that outputs 1 when the total is at least 0 and 0 otherwise — an on/off switch.
- **sigmoid** — a smooth S-shaped activation that squashes any number into a value between 0 and 1.
- **ReLU** — a simple activation that keeps positive numbers and turns negative numbers into 0 (short for "rectified linear unit").
- **loss** — a number that measures how wrong a model's predictions are; learning means lowering it.
- **learning rate** — how big a step the learning rule takes when it adjusts a weight (too small = slow, too big = unstable).
- **parameters (weights)** — the numbers a model learns from data (for a single neuron: its weights and bias).
- **hyperparameters** — the settings a human chooses before learning starts (such as the learning rate); they are not learned from the data.

## Theory in plain words

### What does a neuron compute?

A neuron adds up its inputs, each multiplied by a **weight**, adds a **bias**, and passes the total through an **activation function**:

`total = w1 × x1 + w2 × x2 + b`  →  `output = activation(total)`

- A **weight** says how much an input matters — like how much you trust one piece of evidence.
- A **bias** shifts where the neuron switches on — like leaning the scale toward yes or no.
- An **activation function** decides what to do with the total. Our code uses the **step function**: 1 if the total is at least 0, otherwise 0 — an on/off switch.

With weights 1 and 1 and bias −1.5, the total is only ≥ 0 when *both* inputs are 1: that is AND. With bias −0.5 it turns on when *either* input is 1: that is OR.

### The activation family: step, sigmoid, ReLU

- The **step function** is the simplest switch: 0 or 1.
- The **sigmoid** is a smooth S-shaped curve: any number goes in, a value between 0 and 1 comes out (useful when you want a probability).
- **ReLU** leaves positive numbers alone and turns negatives into 0. It is the most common activation in modern networks because it is simple and works well.

The activation's job is to add a bend. Without it, stacking neurons would still only make one big weighted sum

### Why can't one neuron solve XOR?

XOR is 1 only when its two inputs are different: (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 0. Plot those four points: the two 1s sit on opposite corners of a square, and the two 0s on the other two corners. A single neuron can only cut the input space with one straight line, and no straight line separates those pairs. Our search confirms it: the best any single neuron can do is 3 out of 4. You need more than one neuron working together — Lesson 06 stacks them into layers.

### How does the learning loop work?

Instead of choosing the weights by hand, the neuron *learns* them from examples:

1. Make a guess for an example.
2. Compare the guess with the correct answer — that difference is the error.
3. If it was wrong, nudge each weight a little in the direction that fixes the error. The **learning rate** sets how big the nudge is.
4. Repeat over all the examples, several times, until the guesses come out right.

The **loss** is a number that says how wrong the guesses are overall. Learning means lowering the loss. Watch what happens with a learning rate that is too small (slow) or too big (the nudges overshoot).

### Real vs Toy

| | This toy (Lesson 05) | A real neural network |
|---|---|---|
| Size | 1 neuron, 2 inputs | millions of neurons in many layers |
| Inputs | 0s and 1s | pixels, words, sensor readings — anything turned into numbers |
| Learning | a hand-written nudge rule | gradient descent + backpropagation (Lesson 06), automated by a framework (Lesson 07) |
| Where the weights come from | set by you, or learned by a tiny loop | learned from huge datasets |

The core idea is exactly the same: multiply by weights, add a bias, apply an activation, and adjust the weights to lower the loss.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: set the weights by hand, try different learning rates, and build XOR from two neurons. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

In Lesson 06 you'll stack neurons into layers and train a real network on handwritten digits.
