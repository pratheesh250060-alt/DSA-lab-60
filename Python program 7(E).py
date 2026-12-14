def quick_sort(a):
    if len(a) <= 1:
        return a

    pivot = a[0]

    left = [i for i in a[1:] if i <= pivot]
    right = [i for i in a[1:] if i > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input()))

a = quick_sort(a)

print("Sorted list:", a)
