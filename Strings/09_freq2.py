s = "aabbccc"

freq = {}

for char in s:
    freq[char] = freq.get(char, 0) + 1

first = 0
second = 0
second_char = ""

for char, count in freq.items():
    if count > first:
        second = first
        first = count
        second_char = char
    elif count > second:
        second = count
        second_char = char

if second == 0:
    print("Second most frequent character not found")
else:
    print("Character:", second_char)
    print("Frequency:", second)

