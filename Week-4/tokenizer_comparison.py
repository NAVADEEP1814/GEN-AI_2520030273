

from transformers import AutoTokenizer

TOKENIZERS = {
    "BPE - GPT-2": "gpt2",
    "WordPiece - Multilingual BERT": "bert-base-multilingual-cased",
    "SentencePiece - XLM-R": "xlm-roberta-base"
}

TEXTS = {
    "English": "Artificial intelligence is changing the world.",
    "Telugu": "కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది.",
    "Hindi": "कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।"
}


def load_tokenizers():
    loaded = {}

    for display_name, model_name in TOKENIZERS.items():
        print(f"Loading {display_name}... - tokenizer_comparison.py:22")
        loaded[display_name] = AutoTokenizer.from_pretrained(model_name)

    return loaded


def compare_tokenizers(loaded_tokenizers):
    for language, text in TEXTS.items():
        print("\n - tokenizer_comparison.py:30" + "=" * 75)
        print(f"LANGUAGE: {language} - tokenizer_comparison.py:31")
        print(f"INPUT TEXT: {text} - tokenizer_comparison.py:32")
        print("= - tokenizer_comparison.py:33" * 75)

        for tokenizer_name, tokenizer in loaded_tokenizers.items():
            encoded = tokenizer(
                text,
                add_special_tokens=True,
                truncation=False
            )

            token_ids = encoded["input_ids"]
            tokens = tokenizer.convert_ids_to_tokens(token_ids)

            print(f"\n{tokenizer_name} - tokenizer_comparison.py:45")
            print("Tokens     : - tokenizer_comparison.py:46", tokens)
            print("Token IDs  : - tokenizer_comparison.py:47", token_ids)
            print("Token count: - tokenizer_comparison.py:48", len(token_ids))


def main():
    tokenizers = load_tokenizers()
    compare_tokenizers(tokenizers)


if __name__ == "__main__":
    main()
