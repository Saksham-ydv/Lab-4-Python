import numpy as np

n = int(input().strip())
numbers = list(map(int, input().split()))

if not 2 <= n <= 100:
    raise ValueError("n must be between 2 and 100.")
if len(numbers) != n:
    raise ValueError(f"Expected exactly {n} integers.")

arr = np.array(numbers, dtype=int)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", f"{np.mean(arr):.2f}")
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

result = arr + 5
print("Array after adding 5:", result)
