arr = [1,1,2, 2, 3, 3, 4, 5, 5]

slow = 0
fast = 1

while fast < len(arr):
    if arr[slow] == arr[fast]:
        arr.remove(arr[slow])
        slow+=1
        fast+=1
    if slow != fast:
        slow+=1
        fast+=1

print(arr)