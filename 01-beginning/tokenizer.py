import tiktoken

myModel = tiktoken.model
print(myModel)

enc = tiktoken.encoding_for_model("gpt-4o")

txt = "Hey There. How is it going?"

myList = enc.encode(txt)

print(myList)
print(enc.decode(myList))