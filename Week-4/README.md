# Week-3 – LLM Usage Monitoring

## Objective
The objective of this practical was to connect an LLM application with usage logging so information about model requests can be recorded.

## What I understood
- LLM monitoring means observing how an application uses a language model.
- Token usage gives an idea of how much input and output text the model processes.
- Latency is the time taken to receive a response.
- MongoDB is a NoSQL database that stores information as documents.
- A usage logger can record details about model requests.

## What I worked on
- `main.py` – selects Gemini or Ollama and sends a prompt.
- `llm_client.py` – contains the provider and client logic.
- `usage_logger.py` – records usage information.
- `test_client.py` – contains client tests.
- `.env` – local configuration; do not upload it to GitHub.

The practical uses MongoDB through PyMongo for storing usage information.

## What I learned
Getting an answer from an LLM is not the only important part. It is also useful to record request and usage details so that the application can be monitored.

## How to run
Install the required packages, configure the local `.env` and MongoDB connection, and make sure Ollama is running if choosing that provider. Then run:
```bash
python main.py
```
Choose `gemini` or `ollama`, then enter a prompt.

## My learning
This practical helped me understand LLM usage logging and connecting a Python application to a database.
