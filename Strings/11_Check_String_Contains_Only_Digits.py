s = "123456"
is_digit = True

for char in s:
    if char < '0' or char > '9':
        is_digit = False
        break

print(is_digit)