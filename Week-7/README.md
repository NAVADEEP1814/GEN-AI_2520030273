# Week-7 – Next-Token Probability Inspection

## Objective
The objective of this practical was to inspect the next-token predictions made by a language model.

## What I understood
- A language model predicts the next token based on the previous context.
- A token can be a word or part of a word.
- Logits are raw scores produced by the model before conversion to probabilities.
- Softmax converts logits into probability values.
- Top-K selects the K tokens with the highest predicted probabilities.

## What I worked on
I used `next_token_probs.py`. The program loads the `distilgpt2` tokenizer and model, processes the prompt `The capital of France is`, and displays the top five candidate next tokens, their token IDs, logits and probabilities.

## What I observed
In my run, the displayed candidates included `the`, `home`, `now`, `a` and `being`. Their probabilities were displayed by the program. Exact values can vary with model and execution details.

## How to run
Install the packages listed in the practical's requirements file, then run:
```bash
python next_token_probs.py
```
The model may be downloaded automatically the first time, so an internet connection may be required.

## What I learned
I learned that a language model calculates scores for possible next tokens, converts them into probabilities and can select from the most likely candidates.
