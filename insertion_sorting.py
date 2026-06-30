n = int(input())

arr = []

for _ in range (n):
    arr.append(int(input()))

for i in range(len(arr)):
    j = i
    while j>0 and arr[j-1]>arr[j]:
        temp = arr[j-1]
        arr[j-1] = arr[j]
        arr[j] = temp

        j-=1

print(arr)
