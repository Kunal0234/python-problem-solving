# Reverse words using slicing

def reverse_words(s):
    words = s.split()

    return " ".join(words[::-1])


s = "Python is very powerful"

print(reverse_words(s))