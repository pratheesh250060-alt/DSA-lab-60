import random

def quickselect(a, k):
    if len(a) == 1:
        return a[0]

    pivot = random.choice(a)

    left = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]

    if k <= len(left):
        return quickselect(left, k)
    elif k <= len(left) + len(equal):
        return pivot
    else:
        return quickselect(right, k - len(left) - len(equal))


n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

k = int(input("Enter k value: "))

if 1 <= k <= n:
    print("Kth smallest element:", quickselect(a, k))
else:
    print("Invalid k value")
