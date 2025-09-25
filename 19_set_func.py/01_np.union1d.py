# all the function was same which we already readed in python and in maths 


# union sets = 👉 What it does:
# It finds the unique elements from two arrays combined (like union in math sets).

import numpy as np

a = np.array([1,2,3,4,5,6,7])
b = np.array ([8,9,10,11,12])

a1 = np.union1d(a,b)
print(a1)
\


# output = [ 1  2  3  4  5  6  7  8  9 10 11 12]