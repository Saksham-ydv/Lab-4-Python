import numpy as np

n = int(input("Enter number of elements: "))
values = list(map(float, input(f"Enter {n} numbers separated by spaces: ").split()))

if len(values) != n:
    raise ValueError(f"Please enter exactly {n} numbers.")

arr = np.array(values)

print("\nArray:", arr)
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Standard deviation:", np.std(arr))
print("Sorted array:", np.sort(arr))
