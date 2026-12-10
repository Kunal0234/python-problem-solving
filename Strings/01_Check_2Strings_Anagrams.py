# Check whether two strings are anagrams

def check_anagram(str1, str2):
    if len(str1) != len(str2):
        return False

    return sorted(str1) == sorted(str2)


str1 = "listen"
str2 = "silent"

print(check_anagram(str1, str2))