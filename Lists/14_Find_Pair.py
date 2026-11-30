def find_pair(arr, k):
    seen = set()

    for num in arr:
        if num + k in seen or num - k in seen:
            return True

        seen.add(num)

    return False


arr = [5, 20, 3, 2, 50, 80]
k = 78

print(find_pair(arr, k))
