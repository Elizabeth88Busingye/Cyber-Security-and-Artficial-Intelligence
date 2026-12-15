# Module 2.5 · Deep Learning and Large Language Models

## Learning objectives
- Explain how a neural network learns using gradient descent and backpropagation.
- Describe tokens, embeddings, attention and the transformer architecture at a conceptual level.
- Explain pre-training, fine-tuning, instruction tuning and alignment.
- Describe retrieval-augmented generation (RAG), tool use and agents — and where each adds attack surface.

## Core concepts

### Neural networks
A neural network is a stack of layers; each layer computes a weighted sum of its
inputs and applies a non-linear **activation** (e.g. ReLU). Training repeats:
1. **Forward pass** — compute predictions.
2. **Loss** — measure how wrong they are.
3. **Backward pass** — compute the **gradient**: how much each weight contributed to the error.
4. **Update** — nudge every weight a little in the direction that reduces loss.

That gradient — "which small change to the input or weights most changes the
output?" — is also the attacker's best friend: adversarial examples (Advanced
module 1) use gradients with respect to the *input*.

### From words to numbers
- **Tokens** — text is split into sub-word pieces; models see token IDs, not letters.
  (This is why character-level tricks can sometimes slip past filters.)
- **Embeddings** — each token becomes a vector; similar meanings end up close together.
  Embeddings also power semantic search in RAG systems.

### Transformers and attention
A transformer lets every token "look at" every other token and decide how much
each matters — **self-attention**. Stacking many attention and feed-forward layers
lets the model build rich representations of context. A language model is trained
to predict the next token; at scale, this produces surprisingly general abilities.

### How a chat assistant is made
1. **Pre-training** on large text corpora (next-token prediction).
2. **Instruction tuning** on example conversations.
3. **Preference/alignment training** (e.g. reinforcement learning from human or AI
   feedback) to make it helpful, honest and harmless.
4. **System prompt** and product safeguards at deployment.

Important: the model receives the system prompt, the user's message and any
retrieved documents **as one stream of tokens**. There is no hard boundary between
"instructions" and "data" — the root of prompt injection.

### Retrieval-augmented generation (RAG)
Instead of relying on memorised knowledge, the application retrieves relevant
documents (via embeddings and a vector database) and puts them into the prompt.
Benefits: fresher, more grounded answers. Risks: anything in those documents —
including hidden instructions — reaches the model; access control must happen at
retrieval time.

### Tools and agents
An **agent** is an LLM in a loop that can call **tools** (search, code execution,
email, databases) and decide its next step from the results. Protocols such as the
Model Context Protocol (MCP) standardise how tools are connected. Every tool is a
capability an attacker might try to borrow.

### Limits to keep in mind
Hallucinations (confident but false output), sensitivity to phrasing, knowledge
cut-offs, and non-determinism. Treat model output as **untrusted input** to
whatever consumes it.

## Exercises
1. In your own words, explain to a non-technical friend why an LLM can't reliably tell instructions from data.
2. Sketch a RAG system and mark where access control should be enforced.
3. Follow a free "build a neural network from scratch" course (see resources) and implement gradient descent for a single neuron.

## Check your understanding
1. What does a gradient tell you?
2. Why is retrieval-time access control important in RAG?
3. Why should LLM output be treated like user input?

## Further reading
3Blue1Brown, Andrej Karpathy, MIT 6.S191 and the Hugging Face course are listed in [courses & videos](../../resources/courses-and-videos.md); "Attention Is All You Need" in [papers](../../resources/papers-and-journals.md).
