n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

a.sort()

key = int(input("Enter element to search: "))

low = 0
high = n - 1

while low <= high:
    mid = (low + high) // 2

    if a[mid] == key:
        print("Element found at position:", mid + 1)
        break
    elif a[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")
