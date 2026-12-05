# Find the frequency of each element in a list

def find_frequency(nums):
    freq = {}

    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    return freq


nums = [1, 2, 2, 3, 1, 4, 2]

print(find_frequency(nums))