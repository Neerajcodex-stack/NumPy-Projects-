'''✅ np.intersect1d() – Easy Explanation

👉 What it does:
It finds the common elements between two arrays (like intersection in math sets).

⸻
'''
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7])
b = np.array([5, 6, 7, 8, 9, 10])

a1 = np.intersect1d(a, b)
print(a1)

# output = [5 6 7]