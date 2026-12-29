# # Problem: Find the length of the longest substring
# # without repeating characters.

# s = "abcabcbb"
# max_length = 0

# for i in range(len(s)):
#     temp = ""

#     for j in range(i, len(s)):
#         if s[j] in temp:
#             break

#         temp += s[j]
#         max_length = max(max_length, len(temp))

# print(max_length)
# Problem: Find the length of the longest substring
# without repeating characters.

s = "abcabcbb"

seen = {}
left = 0
max_length = 0

for right in range(len(s)):
    char = s[right]

    if char in seen and seen[char] >= left:
        left = seen[char] + 1

    seen[char] = right

    max_length = max(max_length, right - left + 1)

print(max_length)