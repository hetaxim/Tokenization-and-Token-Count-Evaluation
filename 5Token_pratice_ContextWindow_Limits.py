import tiktoken

#load model
encodings = tiktoken.get_encoding("cl100k_base")

large_text = "AI is the future. " * 10000
print("Token count:", len(encodings.encode(large_text)))
