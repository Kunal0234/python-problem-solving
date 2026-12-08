# Find the product of all elements except the current element

def product_except_self(nums):
    result = []

    for i in range(len(nums)):
        product = 1

        for j in range(len(nums)):
            if i != j:
                product *= nums[j]

        result.append(product)

    return result


nums = [1, 2, 3, 4]

print(product_except_self(nums))