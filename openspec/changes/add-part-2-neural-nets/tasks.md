## 1. Dependencies and shared setup

- [ ] 1.1 Add `requirements-torch.txt` (`torch`, `torchvision`) and make `requirements-dev.txt` include `-r requirements-torch.txt`; verify fresh-venv install works and torch imports on CPU (Colab preinstalls both, so lesson notebooks need no install cell)

## 2. Lesson 05 — A neuron by hand

- [ ] 2.1 Write `lessons/05-neuron-by-hand/README.md` and `lesson.ipynb` (numpy neuron: AND/OR hand weights, XOR limit, learning loop, fixed seed, five-step flow, term cards, theory, Real vs Toy, expected output); verify sections, define-before-use, stdlib+numpy only, no download
- [ ] 2.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the deterministic success-check cell; verify solutions run clean, two headless runs are identical, and README matches

## 3. Lesson 06 — A neural network from scratch

- [ ] 3.1 Write `lessons/06-nn-from-scratch/README.md` and `lesson.ipynb` (numpy MLP on bundled `load_digits`, backprop + mini-batch gradient descent, fixed seed, accuracy floor ≥ 90%, five-step flow, term cards incl. epochs/batches/regularization/dropout, theory, Real vs Toy); verify sections, define-before-use, no download, CPU runtime under about one minute
- [ ] 3.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the success-check cell (accuracy floor assertion + marker); verify solutions run clean, two headless runs are identical, and README matches

## 4. Lesson 07 — The same network in PyTorch

- [ ] 4.1 Write `lessons/07-pytorch/README.md` and `lesson.ipynb` (PyTorch `nn.Module` MLP on the same digits data, DataLoader, loss, optimizer, training loop, fixed seeds, CPU-only, five-step flow, term cards, theory mapping Lesson 06 to PyTorch, Real vs Toy); verify sections, define-before-use, no dataset download, runs in Colab or local torch
- [ ] 4.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the success-check cell (accuracy floor + marker); verify solutions run clean, two headless runs are identical, and README matches

## 5. Lesson 08 — Transfer learning (optional)

- [ ] 5.1 Write `lessons/08-transfer-learning/README.md` and `lesson.ipynb` (pretrained torchvision CNN, frozen features + new head, small downloaded image subset, fixed seeds, CPU, first-run download note, five-step flow, term cards incl. CNN/convolution/pooling/feature extraction/fine-tuning, theory, Real vs Toy); verify sections, define-before-use, download sizes documented
- [ ] 5.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the success-check cell (accuracy floor + marker); verify solutions run clean, two headless runs are identical, and README matches

## 6. Lesson 09 — Embeddings

- [ ] 6.1 Write `lessons/09-embeddings/README.md` and `lesson.ipynb` (bundled original passage, co-occurrence + SVD embeddings, cosine similarity, nearest neighbors, fixed seed, five-step flow, term cards incl. RNN/LSTM/autoencoder/GAN/diffusion, theory, Real vs Toy); verify sections, define-before-use, numpy/sklearn only, no download
- [ ] 6.2 Author `exercises.ipynb` (≥3 TODO exercises) and `solutions.ipynb`, and add the deterministic success-check cell; verify solutions run clean, two headless runs are identical, and README matches

## 7. Glossary, course map, spec check

- [ ] 7.1 Add every Lesson 05–09 term card to `GLOSSARY.md` alphabetically with links; verify alphabetical order and full term-card coverage
- [ ] 7.2 Update root `README.md` to mark Lessons 05–09 **published** with links; verify links resolve and the Part 2 coverage list matches the lessons
- [ ] 7.3 Verify the runtime rules implemented match the Part 1 `course-structure` amendment (numpy lessons offline; 07–08 Colab/local; 08 download allowed) and run `openspec validate add-part-2-neural-nets --strict`; verify it passes

## 8. Validation, review, publish

- [ ] 8.1 Run `python scripts/validate.py` in the dev environment and confirm all Lesson 05–09 notebooks execute headlessly and pass structure checks; verify deterministic outputs match the READMEs
- [ ] 8.2 Do a define-before-use review of Lessons 05–09 READMEs and notebooks; verify term cards, theory, Real vs Toy, and "You should see" match between README and notebooks
- [ ] 8.3 Commit the lessons, requirements, glossary, README and change artifacts and push to `origin main`; verify the Lesson 05–09 Colab badge URLs return 200 and the GitHub READMEs render
