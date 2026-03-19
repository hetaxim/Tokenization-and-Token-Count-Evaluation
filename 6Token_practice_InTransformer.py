from transformers import GPT2Tokenizer

tokenizer = GPT2Tokenizer.from_pretrained("gpt2")

text = "AI is trendy."
tokens = tokenizer.encode(text)

print(tokens)
print("Token count:", len(tokens))