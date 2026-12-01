# Week-2 – Provider-Agnostic LLM Client

## Objective
The objective of this practical was to create a common LLM client that can work with different model providers.

## What I understood
- LLM means Large Language Model.
- Gemini is accessed through Google's GenAI SDK.
- Ollama allows models such as Llama 3.2 to run locally.
- A common interface makes it easier to switch providers without rewriting the main application.
- Unit tests help check whether parts of the program work as expected.

## What I worked on
- `llm_client.py` – contains the client and provider-related code.
- `main.py` – asks me to choose a provider and enter a prompt.
- `test_client.py` – contains tests for the client.
- `requirements.txt` – lists Python dependencies.

## What I learned
I learned how abstraction can hide provider-specific implementation details. The main program can use a common client while the selected provider handles the model request.

## How to run
```bash
python -m pip install -r requirements.txt
python -m unittest test_client.py
python main.py
```
Select `gemini` or `ollama` when prompted. Configure credentials locally if using Gemini, and make sure Ollama is running if using the local provider.

## My learning
This practical helped me understand why a common interface is useful when an application supports more than one LLM provider.
