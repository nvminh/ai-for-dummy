# Lesson 08 — Transfer learning: a giant model in 10 lines

A **pretrained model** has already learned a lot from a huge dataset. **Transfer learning** reuses what it knows for a new task — so you can train a classifier with a few hundred pictures instead of millions. In this lesson you'll take a small pretrained **convolutional neural network** (CNN — a neural network built for images), freeze its layers, and train a new final layer to tell T-shirts, trousers, and bags apart.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/08-transfer-learning/lesson.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nvminh/ai-for-dummy/blob/main/lessons/08-transfer-learning/exercises.ipynb)

> **The one idea:** transfer learning keeps the features a pretrained model already learned and trains only a small new part for the new task — so a few examples go a long way.

## What you'll do

- Load a small pretrained CNN (MobileNetV3-small) that was trained on a million photos.
- Freeze its layers and run 360 clothing photos through it to get a **feature vector** for each image.
- Train a new final layer on those features — and reach ~99% test accuracy with only a few labelled images.
- Learn how **convolution** (a small **filter** sliding over the image), **pooling** (shrinking maps by keeping the strongest signal), **feature extraction** (train only a new final layer), and **fine-tuning** (update some pretrained layers too) work.

## Run it

### Online, in Google Colab (free)

1. Click the **Open in Colab** badge above.
2. In Colab, choose **Runtime → Run all**. No installs are needed — PyTorch and torchvision are already preinstalled in Colab. **The first run needs internet**: it downloads a small pretrained model (~10 MB) and a FashionMNIST subset (~30 MB) into `~/.cache`.

### Locally (Python 3)

From the repository root:

```bash
pip install -r requirements.txt -r requirements-torch.txt
jupyter lab
```

Then open `lessons/08-transfer-learning/lesson.ipynb` and choose **Run → Run All Cells**.

### No account, in the browser (JupyterLite)

Lesson 08 needs PyTorch and downloads a pretrained model, so it runs in Google Colab (recommended) or locally with `requirements-torch.txt` — not in JupyterLite.

## You should see

After running every cell (the first run also prints download progress), the notebook prints:

```text
Dataset ready: 60000 training images, 10000 test images (10 classes)
Training images: 360 | Test images: 120
Pretrained model loaded: MobileNetV3-small
Feature vectors: (360, 576) -> 576 numbers per image
After training the final layer: train accuracy=1.000 test accuracy=0.992 loss=0.008
STEPS=80 LR=0.01: train accuracy=1.000 test accuracy=0.992
✅ Success! Transfer learning works with only a few labelled images.
```

(The Tweak cell prints its own result until you change `STEPS` or `LEARNING_RATE`. The first run shows download progress for the dataset and the pretrained weights.)

## What just happened

You never trained a CNN. You took one that was already trained on a million photos, **froze its layers** (so its weights stayed fixed), and ran our 360 training images through it once to get a **feature vector** of 576 numbers per image. Then you trained a tiny new final layer — 576 numbers → 3 classes — on those features. It reached **0.992** test accuracy with only 360 labelled training images.

That is **transfer learning** by **feature extraction**: the pretrained network already knows how to see; you only taught the last layer which features mean T-shirt, Trouser, or Bag.

## Concepts & Definitions

Every new term in this lesson, in one plain sentence. Every term here also lives in the course glossary: [GLOSSARY.md](../../GLOSSARY.md). Terms from earlier lessons (such as neural network, layer, weights, features, loss, and training set) keep the meanings they had there.

- **convolutional neural network (CNN)** — a neural network built for images: it slides small filters over the picture to find patterns.
- **convolution** — sliding a small filter (a tiny grid of numbers) over an image to produce a map of where a pattern appears.
- **filter (kernel)** — the small grid of numbers that a convolution slides over the image to detect one kind of pattern, such as an edge.
- **pooling** — shrinking a map of activations by keeping only the strongest value in each small region, so the next layer sees the overall pattern.
- **pretrained model** — a model that was already trained on a large dataset and can be reused for a new task.
- **transfer learning** — reusing what a pretrained model learned and adapting it to a new task, which needs far less data.
- **feature extraction** — using a pretrained model's frozen layers to turn inputs into features, then training only a new final layer on them.
- **fine-tuning** — continuing to train some of a pretrained model's layers on new data so it adapts further.
- **frozen layers** — pretrained layers whose weights are kept fixed (not updated) during training.

## Theory in plain words

### How does a CNN see an image?

An image is just a grid of numbers (one brightness value per pixel). A **convolutional neural network (CNN)** is built for grids like this:

- **Convolution:** a small grid of numbers called a **filter** (or kernel) slides across the image. At every position it multiplies the overlapping pixels by the filter's numbers and adds them up, producing one number. The result is a map of where that pattern appears. One filter might light up at edges, another at corners, another at textures.
- **Pooling:** after a convolution, **pooling** shrinks the map by keeping only the strongest value in each small region. That makes the next layer smaller and less fussy about tiny shifts.
- A CNN stacks many convolution and pooling layers. Early layers learn simple patterns (edges, colours); deeper layers combine them into shapes and objects. The last layer turns the features into class scores.

### What does a pretrained model already know?

Our model — MobileNetV3-small — was **pretrained** on ImageNet, a collection of over a million labelled photos in 1,000 categories. Training on that much data taught its convolution layers general visual features (edges, textures, shapes) that are useful far beyond the original categories.

### How does transfer learning work?

**Transfer learning** reuses those layers for a new task:

1. **Feature extraction:** keep the pretrained layers **frozen** (their weights never change), run our images through them once, and keep the output — a **feature vector** of 576 numbers per image. Then train only a new final layer (576 numbers → 3 classes) on those features. That is a tiny amount of learning, so a few hundred labelled images are enough.
2. **Fine-tuning:** if you have more data, you can unfreeze some pretrained layers and keep training them too, with a small learning rate. The model adapts further to the new task.

The hard part — learning to see — is already done. You only teach the model which features mean "T-shirt", "Trouser", or "Bag".

### Real vs Toy

| | This toy (Lesson 08) | Real transfer learning |
|---|---|---|
| Pretrained model | MobileNetV3-small (a few million parameters) | models with billions of parameters |
| Pretrained on | ImageNet (1.3 million images, 1,000 classes) | billions of images and text |
| New task data | 360 training images across 3 classes | thousands to millions of labelled examples |
| What we train | one new final layer | the final layer, or the whole model (fine-tuning) |

With 360 images the new layer reaches 0.992 test accuracy. Training a CNN from scratch on 360 images would do far worse — the pretrained features are doing most of the work.

## Now try

Open [`exercises.ipynb`](exercises.ipynb) for three short challenges: try much fewer training images, train the final layer for fewer or more steps, and compare with a randomly initialised network. Try them before peeking at [`solutions.ipynb`](solutions.ipynb).

In Lesson 09 you'll turn words into **embeddings** — meaning as numbers — and meet the other neural-network families.
