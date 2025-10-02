import tiktoken

def count_tokens(text: str, model_name: str = "gpt-4") -> int:
    """Count the number of tokens in a text string."""
    encoding = tiktoken.encoding_for_model(model_name)
    return len(encoding.encode(text))

# Read the file
with open('dataset.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# Count and print the tokens
token_count = count_tokens(content)
print(f"The file contains {token_count} tokens.")
