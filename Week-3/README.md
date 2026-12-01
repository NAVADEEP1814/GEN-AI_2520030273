# Week-4 – Tokenizer Lab

## Objective
The objective of this practical was to compare how tokenizers split text into tokens.

## What I understood
- Tokenization converts text into smaller units called tokens.
- A token can be a word, part of a word or another text unit.
- BPE means Byte Pair Encoding.
- WordPiece is a subword tokenization method.
- SentencePiece can tokenize text without depending on spaces between words.
- Different tokenizers can produce different token counts for the same text.

## What I worked on
I used `tokenizer_comparison.py` to compare tokenization. The practical considers English, Telugu and Hindi text and helps observe how token counts can differ.

## Files
- `tokenizer_comparison.py` – performs the tokenizer comparison.
- `requirements.txt` – lists the required packages.

## How to run
```bash
python -m pip install -r requirements.txt
python tokenizer_comparison.py
```
The first run may need an internet connection if tokenizer resources have to be downloaded.

## What I learned
I learned that tokenization is important in NLP and LLM applications because token counts affect how text is processed and how much of a model's context window is used.
