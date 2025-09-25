'''✅ What .astype(np.int32) does:
	•	It creates a new array by converting the elements of the original array into the specified data type (int32).
	•	Example:
	•	If the original array was int64 (which takes 8 bytes per element).
	•	After converting to int32, each element will now take 4 bytes (half the memory).
    ✅ Why This Might Matter:
	•	Memory Efficiency:
If your array has a large number of elements and you dont need the large range of int64, using int32 helps reduce memory usage.'''








import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10 , )  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D


# ## Convert data type to int32 explicitly
# a = a3.astype(np.int32)

# print(a)
print(a3.dtype)       # before using comamd it was 64


a = a3.astype(np.int32)
print(a)


print(a.dtype)       # after using comamnd it was 32



#output
#int64 before
# [[[0 1]
#   [2 3]]

#  [[4 5]
#   [6 7]]]
# int32 after
