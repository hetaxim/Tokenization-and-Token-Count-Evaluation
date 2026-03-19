import tiktoken

# Load GPT tokenizer - pre-trained token vocabulary that has rules for splitting words into subword pieces and handling punctuation, spaces, numbers
encoding = tiktoken.get_encoding("cl100k_base")

print("Tokenizer loaded successfully!")

# sample text
sampletext = " AI is trendy.."

## Exercise 1 Converting Text into Token
tokens = encoding.encode(sampletext)

#printing token

print("Original text:")
print(sampletext)
print("\nTokens:")
print(tokens)
print("\nNumber of tokens:")
print(len(tokens))

## Exercise 2 Converting Token back to Text

converted = encoding.decode(tokens)
print(converted)




