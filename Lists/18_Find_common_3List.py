# Find common elements in three lists

def common_elements(list1, list2, list3):
    result = []

    for num in list1:
        if num in list2 and num in list3:
            if num not in result:
                result.append(num)

    return result


list1 = [1, 5, 10, 20, 40, 80]
list2 = [6, 7, 20, 80, 100]
list3 = [3, 4, 15, 20, 30, 80]

print(common_elements(list1, list2, list3))