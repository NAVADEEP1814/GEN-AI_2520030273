# Week-6 – Golden Set and Baseline Evaluation

## Objective
The objective of this practical was to prepare a Golden Set of questions and run the first baseline evaluation using Llama 3.2.

## What I understood
- A Golden Set is a collection of predefined questions with expected answers, keywords and source references.
- A baseline is the first measurement used for later comparisons.
- Keyword coverage checks how many expected keywords appear in a model's answer.
- A result is marked `PASS` when keyword coverage is at least 60%; otherwise it is marked `REVIEW`.
- CSV is a convenient format for storing evaluation results.

## What I worked on
- `golden_set.json` – contains 30 questions (Q001–Q030), expected answers, keywords and sources.
- `main.py` – sends each question to the local Ollama API using `llama3.2`, checks keyword coverage and writes the results.
- `requirements.txt` – contains the Python dependency `requests`.
- `baseline_results.csv` – generated evaluation results.

## Baseline result from my run
- Model: Llama 3.2 through Ollama
- Total questions: 30
- Successful responses: 30
- PASS: 11
- REVIEW: 19
- Errors: 0
- Average keyword coverage: 48.06%
- Release label: v0.1

Keyword coverage is a simple evaluation measure. It does not by itself prove that an answer is fully correct.

## How to run
Start Ollama and make sure `llama3.2` is available. Then run:
```bash
python -m pip install -r requirements.txt
python main.py
```
The program generates `baseline_results.csv`.

## What I learned
I learned how to prepare a fixed evaluation dataset, run the same questions against an LLM, calculate keyword coverage and save a baseline as Release v0.1.
