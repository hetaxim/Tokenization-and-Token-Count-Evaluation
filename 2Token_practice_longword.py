import token

import tiktoken

#load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")
print("Tokenizer loaded successfully!")

longtext = "Extra-curricular activities"
tokens = encoding.encode(longtext)
print("Token count: ", len(tokens))
#Conver

for t in tokens:
    print(encoding.decode([t]))
