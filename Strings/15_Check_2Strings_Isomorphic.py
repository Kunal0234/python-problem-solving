s1 = "egg"
s2 = "add"

mapping1 = {}
mapping2 = {}

if len(s1) != len(s2):
    print(False)
else:
    result = True

    for a, b in zip(s1, s2):
        if a in mapping1 and mapping1[a] != b:
            result = False
            break

        if b in mapping2 and mapping2[b] != a:
            result = False
            break

        mapping1[a] = b
        mapping2[b] = a

    print(result)