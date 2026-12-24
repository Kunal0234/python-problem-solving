# s = "python is easy to learn"

# result = s.title()

# print(result)



s = "python is easy to learn"

words = s.split()
result = []

for word in words:
    result.append(word[0].upper() + word[1:])

print(" ".join(result))