import tiktoken

#load the model
encoding = tiktoken.get_encoding("cl100k_base")
print("Tokenizer loaded successfully!")
#Get short and long text

shorttext = "AI is trendy."
tokens = encoding.encode(shorttext)

longtext = shorttext * 50
tokens2 = encoding.encode(longtext)

print("\nToken counts of short text:", len(tokens))
print("\nToken counts of long text:", len(tokens2))



