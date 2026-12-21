s = "programming"
seen = set()

for char in s:
    if char in seen:
        print(char)
        break
    seen.add(char)
else:
    print("No repeated character")