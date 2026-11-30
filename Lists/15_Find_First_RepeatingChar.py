def first_non_repeating(nums):
    freq = {}

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    for num in nums:
        if freq[num] == 1:
            return num

    return None


nums = [4, 5, 1, 2, 1, 4, 5]

print(first_non_repeating(nums))