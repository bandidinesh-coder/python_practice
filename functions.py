# #print("hari"*5)
# print("hari ganesh".swapcase())
# print("hari****".rjust(6,"&"))

# text="hariganesh"
# print(text.find("g"))
# print(text.count("g"))
# print(text.index("g"))
# print(text.rfind("g"))
# print(text.endswith("h"))
# print(text.startswith("g"))
# print(text.isalnum())



# text="hari@1234"
# table=str.maketrans("hari","1234","@")
# r=text.translate(table)
# print(r)
# text="****hari----"
# print(text.rstrip("-"))
# print(text.lstrip("*"))
text="hariganesh@1234**"
table=text.maketrans("hari","1234","@*")
r=text.translate(table)
print(r)