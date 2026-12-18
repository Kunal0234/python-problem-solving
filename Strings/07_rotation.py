s1 = "abcd"
s2 = "cdab"

is_rotation = False

if len(s1) == len(s2):
    combined = s1 + s1

    for i in range(len(s1)):
        if combined[i:i + len(s2)] == s2:
            is_rotation = True
            break

print(is_rotation)