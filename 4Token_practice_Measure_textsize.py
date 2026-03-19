import tiktoken

encodings = tiktoken.get_encoding("cl100k_base")
print("Tokenizer loaded successfully!")

texts = [
    "Hello",
    "AI is trendy.",
    "Extra-curricular activities should have AI as subject" * 5
    ]
for t in texts:
    token_count = len(encodings.encode(t))
    print("\nText length (in characters): ", len(t))
    print("Token count: ", token_count)

