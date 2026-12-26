s = "Python is easy to learn"

count = 0
in_word = False

for char in s:
    if char != " " and not in_word:
        count += 1
        in_word = True
    elif char == " ":
        in_word = False

print("Total words:", count)