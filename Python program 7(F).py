n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

key = int(input("Enter element to search: "))

for i in range(n):
    if a[i] == key:
        print("Element found at position:", i + 1)
        break
else:
    print("Element not found")
