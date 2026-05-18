arr = [5, 3, 4, 1, 2]

for i in range(1, len(arr)):

    current = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > current:
        arr[j + 1] = arr[j]
        j = j - 1

    arr[j + 1] = current

print(arr)

# bubble sort 
arr = [5, 1, 4, 2, 8]

n = len(arr)

for i in range(n):

    for j in range(0, n - i - 1):

        if arr[j] > arr[j + 1]:

            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp

print(arr)