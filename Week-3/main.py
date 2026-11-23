
import os
from dotenv import load_dotenv

from llm_client import GeminiProvider, OllamaProvider, LLMClient
from usage_logger import UsageLogger


# Load environment variables from .env
load_dotenv(override=True)


def main():

    usage_logger = UsageLogger()

    try:
        provider_name = input(
            "Choose provider (gemini/ollama): "
        ).strip().lower()

        # Select Gemini provider
        if provider_name == "gemini":

            api_key = os.getenv("GEMINI_API_KEY")

            if not api_key:
                raise ValueError(
                    "Gemini API key not found in .env"
                )

            provider = GeminiProvider(api_key)

        # Select Ollama provider
        elif provider_name == "ollama":

            provider = OllamaProvider("llama3.2")

        else:
            raise ValueError(
                "Invalid provider selected. Choose gemini or ollama."
            )

        # Create common LLM client
        client = LLMClient(provider, usage_logger)

        # Get user prompt
        prompt = input("Enter your question: ")

        # Generate response
        answer = client.generate(prompt)

        # Display response
        print("\nLLM Response: - main.py:54")
        print(answer)

    finally:
        usage_logger.close()


if __name__ == "__main__":
    main()
