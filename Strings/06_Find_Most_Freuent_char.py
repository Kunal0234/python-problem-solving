s = "success"

max_count = 0
max_char = ""

for char in s:
    count = s.count(char)

    if count > max_count:
        max_count = count
        max_char = char

print("Character:", max_char)
print("Frequency:", max_count)