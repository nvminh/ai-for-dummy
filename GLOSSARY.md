# Glossary

Every term the course defines, in alphabetical order, with a one-sentence plain-English definition and the lesson that introduces it. Terms are added here as lessons are published.

| Term | Plain definition | Introduced in |
|---|---|---|
| accuracy | the fraction of a model's predictions that are correct. | [Lesson 02](lessons/02-first-classifier/README.md) |
| activation function | the rule that turns a neuron's weighted sum into its output (for example, a step or a smooth curve). | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| agent | a program that loops: an LLM chooses an action (often a tool), the program runs it, and the result goes back to the model until it gives a final answer. | [Lesson 14](lessons/14-agent/README.md) |
| agent loop | the repeated cycle plan → act → observe: the model plans, the program acts (runs a tool), and the result is observed and added to the context. | [Lesson 14](lessons/14-agent/README.md) |
| algorithm | a step-by-step procedure; here, the learning method that turns examples into a model. | [Lesson 02](lessons/02-first-classifier/README.md) |
| algorithmic bias | a systematic tendency of an AI system to give different or unfair results for some groups or situations. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| alignment (RLHF/DPO) | extra training after pre-training that teaches a model to follow instructions and be helpful: RLHF uses human feedback as a reward, while DPO learns from pairs of preferred and rejected answers. | [Lesson 10](lessons/10-next-token/README.md) |
| application | a program people can use to do a task; here, a small app that answers questions from your notes. | [Lesson 18](lessons/18-capstone/README.md) |
| artificial intelligence (AI) | a broad name for computer programs that do things that normally need human intelligence, such as recognizing an image, translating text, or writing a reply. | [Lesson 00](lessons/00-hello-ai/README.md) |
| artificial neuron (perceptron) | a tiny computing unit that multiplies each input by a weight, adds them up with a bias, and passes the total through an activation function. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| autoencoder | a network that compresses its input to a small code and reconstructs it, learning useful features along the way. | [Lesson 09](lessons/09-embeddings/README.md) |
| automatic differentiation (autograd) | PyTorch's ability to work backwards through a computation and find how much each value affected the loss automatically. | [Lesson 07](lessons/07-pytorch/README.md) |
| backpropagation | working backwards from the loss through the layers to find how much each weight contributed to the error. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| batch | a small group of training examples processed together before one weight update (also called a mini-batch). | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| benchmark | a standard, published set of tests used to compare models with each other. | [Lesson 16](lessons/16-hallucination/README.md) |
| bias | a number added to the weighted sum that shifts where the neuron switches on (its threshold). | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| chain-of-thought | asking a chat AI to work through a problem step by step before giving its final answer. | [Lesson 01](lessons/01-chat-ai/README.md) |
| chain-of-thought prompting | asking a model to work through a problem step by step before giving its final answer. | [Lesson 11](lessons/11-prompting-patterns/README.md) |
| chat AI (AI assistant) | a chat interface to a large language model that replies to your messages in a conversation. | [Lesson 01](lessons/01-chat-ai/README.md) |
| chunking | splitting documents into small pieces (chunks) that can be indexed and retrieved one at a time. | [Lesson 13](lessons/13-rag/README.md) |
| citation | naming the source (here, a numbered note) that supports part of an answer. | [Lesson 13](lessons/13-rag/README.md) |
| class imbalance | when one class far outnumbers another in the data, so a lazy majority guess can score high accuracy. | [Lesson 04](lessons/04-evaluation/README.md) |
| classification threshold | the probability cutoff above which a model's score is turned into a positive prediction. | [Lesson 04](lessons/04-evaluation/README.md) |
| classifier | a model that predicts which category (class) an example belongs to. | [Lesson 02](lessons/02-first-classifier/README.md) |
| closed model | a model you can only use through a company's API or app; you cannot download its weights. | [Lesson 15](lessons/15-finetuning-open-models/README.md) |
| co-occurrence | two words appearing near each other in the text; counting it is how our embeddings learn who belongs with whom. | [Lesson 09](lessons/09-embeddings/README.md) |
| compute | the processing power used to run (and train) models; more compute means more energy and more cost. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| confusion matrix | a table counting a model's correct and mistaken predictions for each class: true and false positives and negatives. | [Lesson 04](lessons/04-evaluation/README.md) |
| context window | how much text (measured in tokens) a chat AI can consider at once: your prompt, the conversation so far, and its reply all count toward it. | [Lesson 01](lessons/01-chat-ai/README.md) |
| convolution | sliding a small filter (a tiny grid of numbers) over an image to produce a map of where a pattern appears. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| convolutional neural network (CNN) | a neural network built for images: it slides small filters over the picture to find patterns. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| cosine similarity | a measure of how similar two vectors are: the cosine of the angle between them, from 1 (same direction) to −1 (opposite). | [Lesson 09](lessons/09-embeddings/README.md) |
| cross-entropy | the loss function commonly used for classification: it grows large when the correct class gets a low probability. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| data (training text) | the examples an AI learns from; in Lesson 00, the short story our predictor reads. | [Lesson 00](lessons/00-hello-ai/README.md) |
| data governance | the rules and practices for who may collect, see, store, and delete data. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| DataLoader | a PyTorch helper that hands the training data to the model in shuffled batches. | [Lesson 07](lessons/07-pytorch/README.md) |
| dataset | the collection of examples (features plus labels) that a model learns from or is tested on. | [Lesson 02](lessons/02-first-classifier/README.md) |
| decision tree | a model that asks a series of yes/no questions about the features to reach an answer. | [Lesson 02](lessons/02-first-classifier/README.md) |
| deep learning | machine learning that uses layered neural networks to learn patterns; you will build one in Part 2. | [Lesson 02](lessons/02-first-classifier/README.md) |
| deployment | putting an application somewhere people (or you) can actually use it, with the resources and setup it needs. | [Lesson 18](lessons/18-capstone/README.md) |
| device (CPU/GPU) | where the tensors and the model live and compute: the processor (CPU) or a graphics card (GPU). | [Lesson 07](lessons/07-pytorch/README.md) |
| diffusion | a generative method that learns to create data by removing noise step by step (used by many image generators). | [Lesson 09](lessons/09-embeddings/README.md) |
| dimension | one number's slot in a vector; an embedding with 5 dimensions is a list of 5 numbers. | [Lesson 09](lessons/09-embeddings/README.md) |
| dimensionality reduction (SVD) | shrinking a big table of numbers to a few important dimensions while keeping its main patterns (SVD is the standard method). | [Lesson 09](lessons/09-embeddings/README.md) |
| dropout | a regularization trick that randomly ignores some neurons during each training step so the network cannot rely on any single one. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| embedding | a list of numbers (a vector) that represents the meaning of a word or item, so that similar items have similar vectors. | [Lesson 09](lessons/09-embeddings/README.md) |
| epoch | one full pass through the whole training set. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| evaluation (evals) | a fixed set of test questions you run again and again to see whether a model (or a prompt) is getting better or worse. | [Lesson 16](lessons/16-hallucination/README.md) |
| F1 score | a single number that balances precision and recall (their harmonic mean). | [Lesson 04](lessons/04-evaluation/README.md) |
| fairness | making sure an AI system treats groups of people justly; often measured by comparing rates between groups. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| false negatives | positive examples that the model wrongly left as negative. | [Lesson 04](lessons/04-evaluation/README.md) |
| false positives | negative examples that the model wrongly flagged as positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| feature extraction | using a pretrained model's frozen layers to turn inputs into features, then training only a new final layer on them. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| features | the measurable inputs that describe each example (for an iris flower: sepal length, sepal width, petal length, petal width). | [Lesson 02](lessons/02-first-classifier/README.md) |
| few-shot examples | giving a chat AI a few examples of the input and the output you want so it copies the pattern. | [Lesson 01](lessons/01-chat-ai/README.md) |
| few-shot prompting | giving a model a few examples of the task (with the answers you expect) before asking it to do the task. | [Lesson 11](lessons/11-prompting-patterns/README.md) |
| filter (kernel) | the small grid of numbers that a convolution slides over the image to detect one kind of pattern, such as an edge. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| fine-tuning | continuing to train some of a pretrained model's layers on new data so it adapts further. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| forward pass | running inputs through the network's layers to produce an output. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| frozen layers | pretrained layers whose weights are kept fixed (not updated) during training. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| function calling (tool calling) | letting a model ask your program to run a function (a tool): the model returns a tool name and arguments, your program runs it, and returns the result. | [Lesson 12](lessons/12-structured-output/README.md) |
| generalization | a model's ability to do well on new, unseen examples rather than only on the ones it learned from. | [Lesson 03](lessons/03-overfitting/README.md) |
| generative adversarial network (GAN) | two networks trained against each other: a generator makes fakes and a discriminator tries to spot them. | [Lesson 09](lessons/09-embeddings/README.md) |
| gradient descent | the learning method that repeatedly nudges every weight a little in the direction that lowers the loss. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| greedy choice | always picking the single most likely option; in Lesson 00, always picking the word that followed most often. | [Lesson 00](lessons/00-hello-ai/README.md) |
| grounding | basing a model's answer on sources you provide (the retrieved notes) instead of only what it remembers. | [Lesson 13](lessons/13-rag/README.md) |
| guardrail | a limit or check that keeps an agent (or any AI system) safe and bounded, such as a maximum number of steps or a list of allowed tools. | [Lesson 14](lessons/14-agent/README.md) |
| hallucination | when a chat AI states something false confidently because it predicted plausible-sounding text rather than checking facts. | [Lesson 01](lessons/01-chat-ai/README.md) |
| hidden layer | a layer between the input and the output whose useful features the network learns by itself. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| hyperparameters | the settings a human chooses before learning starts (such as the learning rate); they are not learned from the data. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| instruction tuning | extra training that teaches a model to follow instructions and chat helpfully. | [Lesson 01](lessons/01-chat-ai/README.md) |
| JSON | a common text format for data: names in double quotes, colons, values, commas, and curly braces, like {"day": "Saturday"}. | [Lesson 12](lessons/12-structured-output/README.md) |
| JSON schema | a description of the fields and types a JSON answer must have. | [Lesson 12](lessons/12-structured-output/README.md) |
| k-means clustering | an unsupervised method that groups examples into k clusters by closeness to cluster centers. | [Lesson 02](lessons/02-first-classifier/README.md) |
| k-nearest neighbors (k-NN) | a classifier that finds the k training examples most similar to a new example and lets them vote on the answer. | [Lesson 02](lessons/02-first-classifier/README.md) |
| knowledge cutoff | the date of the newest information a model's training data contained; the model cannot know events after that unless you tell it. | [Lesson 16](lessons/16-hallucination/README.md) |
| labels | the correct answers in a supervised dataset (for an iris flower: its species). | [Lesson 02](lessons/02-first-classifier/README.md) |
| language model | a model that predicts the next word (or piece of a word) of a piece of text. | [Lesson 00](lessons/00-hello-ai/README.md) |
| layer | a row of neurons that reads the same inputs and passes its outputs on to the next layer. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| learning rate | how big a step the learning rule takes when it adjusts a weight (too small = slow, too big = unstable). | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| linear regression | predicting a number by fitting the best straight line through the data. | [Lesson 02](lessons/02-first-classifier/README.md) |
| LLM (large language model) | a very large language model that has learned from huge amounts of text, like the AI chat assistants you may have used. | [Lesson 00](lessons/00-hello-ai/README.md) |
| local model runtime (Ollama) | a program that downloads an open-weights model and runs it on your own computer (Ollama is a popular example). | [Lesson 15](lessons/15-finetuning-open-models/README.md) |
| logistic regression | predicting one of two classes by turning a score into a probability with an S-shaped curve. | [Lesson 02](lessons/02-first-classifier/README.md) |
| long short-term memory (LSTM) | a kind of RNN with gates that decide what to remember and what to forget. | [Lesson 09](lessons/09-embeddings/README.md) |
| LoRA | a fine-tuning trick that trains a small set of adapter weights instead of all of the model's weights, making fine-tuning much cheaper. | [Lesson 15](lessons/15-finetuning-open-models/README.md) |
| loss | a number that measures how wrong a model's predictions are; learning means lowering it. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| loss function | the formula that turns how wrong the predictions are into one number that training tries to minimize. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| machine learning | a way of building AI where the computer learns patterns from examples instead of being given every rule by hand. | [Lesson 00](lessons/00-hello-ai/README.md) |
| majority class | the class that most examples in the dataset belong to. | [Lesson 04](lessons/04-evaluation/README.md) |
| model | what an AI has learned from its examples; you give it something (like a starting word) and it gives back a guess. | [Lesson 00](lessons/00-hello-ai/README.md) |
| model complexity | how flexible a model is: how complicated a rule it can represent (for example, the depth of a decision tree or k in k-nearest neighbors). | [Lesson 03](lessons/03-overfitting/README.md) |
| multilayer perceptron (MLP) | a neural network with one or more hidden layers of neurons between the input layer and the output layer. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| naive Bayes | a classifier that uses probability to pick the most likely class, assuming the features are independent. | [Lesson 02](lessons/02-first-classifier/README.md) |
| neural network | a model made of layers of connected neurons that learns patterns from examples. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| next-word prediction | the task of guessing which word comes next after the words you already have. | [Lesson 00](lessons/00-hello-ai/README.md) |
| nn.Module | the PyTorch base class for a model: you define its layers in `__init__` and how data flows through them in `forward`. | [Lesson 07](lessons/07-pytorch/README.md) |
| open-weights model | a model whose weights are published so anyone can download and run it. | [Lesson 15](lessons/15-finetuning-open-models/README.md) |
| optimizer | the PyTorch object that updates the model's weights using the gradients (for example SGD or Adam). | [Lesson 07](lessons/07-pytorch/README.md) |
| overfitting | when a model learns its training examples too well (including their noise) and does worse on new examples. | [Lesson 03](lessons/03-overfitting/README.md) |
| parameters (weights) | the numbers inside a real model that get adjusted during learning; our toy stores counts instead of parameters. | [Lesson 00](lessons/00-hello-ai/README.md) |
| parsing | turning text such as a JSON string into program values (a Python dictionary) that your code can use. | [Lesson 12](lessons/12-structured-output/README.md) |
| pattern | something that repeats in a regular way in the examples, such as which word often follows another word. | [Lesson 00](lessons/00-hello-ai/README.md) |
| personal data (PII) | information that can identify a person (name, address, email, ID numbers, photos); PII stands for personally identifiable information. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| pooling | shrinking a map of activations by keeping only the strongest value in each small region, so the next layer sees the overall pattern. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| positional encoding | information added to each token's vector so the model knows where in the sequence the token sits. | [Lesson 10](lessons/10-next-token/README.md) |
| positive class | the class a model is trying to detect (for example, a rare disease or fraud); the other class is the negative class. | [Lesson 04](lessons/04-evaluation/README.md) |
| pre-training | the first training stage of a language model: predicting the next token over huge amounts of text. | [Lesson 10](lessons/10-next-token/README.md) |
| precision | of all the examples a model flagged as positive, the fraction that truly are positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| prediction | a guess about what comes next, made from the patterns a model has learned. | [Lesson 00](lessons/00-hello-ai/README.md) |
| pretrained model | a model that was already trained on a large dataset and can be reused for a new task. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| privacy | protecting people's personal information from being exposed, misused, or kept longer than needed. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| probability | how likely something is, written as a number from 0 (impossible) to 1 (certain) or as a percentage; in Lesson 00 it is estimated simply by counting. | [Lesson 00](lessons/00-hello-ai/README.md) |
| prompt | the message or instructions you give a chat AI to get its response. | [Lesson 01](lessons/01-chat-ai/README.md) |
| prompt engineering | the skill of writing and refining prompts to get the answer you want. | [Lesson 01](lessons/01-chat-ai/README.md) |
| prompt template | a reusable piece of prompt text with slots you fill in, so the same wording is used for every input. | [Lesson 11](lessons/11-prompting-patterns/README.md) |
| prototype | a first working version of an application, made to prove the idea before building the full product. | [Lesson 18](lessons/18-capstone/README.md) |
| PyTorch | an open-source Python library for building and training neural networks with tensors and automatic gradients. | [Lesson 07](lessons/07-pytorch/README.md) |
| quantization | storing a model's weights in fewer bits (smaller numbers) so it takes less memory and runs faster, with a small quality cost. | [Lesson 15](lessons/15-finetuning-open-models/README.md) |
| random forest | a collection of decision trees, each grown on a random part of the data, whose votes are combined. | [Lesson 02](lessons/02-first-classifier/README.md) |
| random seed | a starting number that makes a random-looking choice repeatable: the same seed always produces the same sequence of choices. | [Lesson 00](lessons/00-hello-ai/README.md) |
| recall | of all the examples that truly are positive, the fraction the model found. | [Lesson 04](lessons/04-evaluation/README.md) |
| recurrent neural network (RNN) | a neural network that keeps a memory of previous inputs, which makes it good for sequences like text. | [Lesson 09](lessons/09-embeddings/README.md) |
| regularization | techniques that make a model simpler or penalize complexity so it does not memorize the training examples. | [Lesson 03](lessons/03-overfitting/README.md) |
| reinforcement learning | learning by trial and error, where good actions earn rewards and bad actions are penalized. | [Lesson 02](lessons/02-first-classifier/README.md) |
| ReLU | a simple activation that keeps positive numbers and turns negative numbers into 0 (short for "rectified linear unit"). | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| responsible AI checklist | a short list of questions to ask before sharing an AI app: does it cite its sources? can it say "I don't know"? does it avoid collecting personal data? has someone tested it? is its cost known? | [Lesson 18](lessons/18-capstone/README.md) |
| retrieval | the step that picks the best-matching chunks for a question. | [Lesson 13](lessons/13-rag/README.md) |
| retrieval-augmented generation (RAG) | finding the most relevant pieces of your documents and putting them in the prompt so the model answers from them. | [Lesson 13](lessons/13-rag/README.md) |
| sampling | choosing the next token from the model's probability scores; temperature, top-k, and top-p control how adventurous the choice is. | [Lesson 10](lessons/10-next-token/README.md) |
| self-attention | the mechanism where each token looks at the other tokens in the context and weighs how relevant each one is to it. | [Lesson 10](lessons/10-next-token/README.md) |
| sigmoid | a smooth S-shaped activation that squashes any number into a value between 0 and 1. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| softmax | the function that turns a layer's scores into probabilities that add up to 1. | [Lesson 06](lessons/06-nn-from-scratch/README.md) |
| step function | an activation that outputs 1 when the total is at least 0 and 0 otherwise — an on/off switch. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| step limit | the maximum number of loop steps an agent may take before it is stopped. | [Lesson 14](lessons/14-agent/README.md) |
| structured output | asking a model to reply in a fixed, machine-readable format (such as JSON) so a program can use the answer. | [Lesson 12](lessons/12-structured-output/README.md) |
| supervised learning | learning a rule from examples that include the right answer (labels), so the model can predict the answer for new examples. | [Lesson 02](lessons/02-first-classifier/README.md) |
| support vector machine (SVM) | a classifier that finds the boundary with the widest gap between the classes. | [Lesson 02](lessons/02-first-classifier/README.md) |
| system instruction (role prompt) | an instruction that sets the model's role or rules for the whole conversation (for example: "You are a strict film critic"). | [Lesson 11](lessons/11-prompting-patterns/README.md) |
| temperature | a setting that controls how random a model's next-token choices are: low is predictable, high is creative and varied. | [Lesson 01](lessons/01-chat-ai/README.md) |
| tensor | a multi-dimensional array of numbers; PyTorch's basic data type, and it can remember how it was computed so gradients can be found. | [Lesson 07](lessons/07-pytorch/README.md) |
| test error | how often a model is wrong on examples it has never seen. | [Lesson 03](lessons/03-overfitting/README.md) |
| test set | the part of the dataset kept aside to check the model on examples it has never seen. | [Lesson 02](lessons/02-first-classifier/README.md) |
| token | a small chunk of text (a whole word, part of a word, or a punctuation mark) that a real language model reads and predicts; Lesson 00's toy handles whole words, while real models use tokens. | [Lesson 00](lessons/00-hello-ai/README.md) |
| token cost | the price of using an LLM API, usually charged per million tokens of input and output. | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| token embedding | the vector of numbers a model learns for each token; tokens used in similar ways get similar vectors. | [Lesson 10](lessons/10-next-token/README.md) |
| tokenization | splitting text into tokens (known words or word pieces) before a model reads it. | [Lesson 10](lessons/10-next-token/README.md) |
| tool | a function your program lets the model call (for example a calculator or a lookup). | [Lesson 12](lessons/12-structured-output/README.md) |
| train/test split | the act of dividing a dataset into a training set and a test set. | [Lesson 02](lessons/02-first-classifier/README.md) |
| training error | how often a model is wrong on the examples it learned from. | [Lesson 03](lessons/03-overfitting/README.md) |
| training set | the part of the dataset the model learns from. | [Lesson 02](lessons/02-first-classifier/README.md) |
| training-data bias | bias that comes from the data a model learned from (who is in it, how they are labelled, and what is missing). | [Lesson 17](lessons/17-bias-privacy-cost/README.md) |
| transfer learning | reusing what a pretrained model learned and adapting it to a new task, which needs far less data. | [Lesson 08](lessons/08-transfer-learning/README.md) |
| transformer | the neural-network architecture built from self-attention layers that powers modern language models. | [Lesson 10](lessons/10-next-token/README.md) |
| true negatives | negative examples that the model correctly left as negative. | [Lesson 04](lessons/04-evaluation/README.md) |
| true positives | positive examples that the model correctly flagged as positive. | [Lesson 04](lessons/04-evaluation/README.md) |
| underfitting | when a model is too simple to capture the pattern even in its training examples, so it does poorly on both training and test data. | [Lesson 03](lessons/03-overfitting/README.md) |
| unsupervised learning | finding structure or groups in examples that have no labels. | [Lesson 02](lessons/02-first-classifier/README.md) |
| user interface (UI) | the part of a program people see and interact with (buttons, text boxes, windows). | [Lesson 18](lessons/18-capstone/README.md) |
| validation | checking that parsed data has every required field and the right type. | [Lesson 12](lessons/12-structured-output/README.md) |
| vector | an ordered list of numbers; an arrow in space with one number per dimension. | [Lesson 09](lessons/09-embeddings/README.md) |
| vector search | finding the chunks whose vectors are most similar to the question's vector. | [Lesson 13](lessons/13-rag/README.md) |
| verification | checking a claim against a trusted source before you rely on it. | [Lesson 16](lessons/16-hallucination/README.md) |
| weight | how much an input matters to a neuron: the number the input is multiplied by. | [Lesson 05](lessons/05-neuron-by-hand/README.md) |
| zero-shot prompting | asking a model to do a task with instructions only and no examples. | [Lesson 11](lessons/11-prompting-patterns/README.md) |
