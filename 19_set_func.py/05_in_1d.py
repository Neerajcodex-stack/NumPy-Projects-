
# batyenge hum ki kya ye digit avilabe hai ya nhi series mai toh ye dhekn e ke key hai 



import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7])
b = np.array([5, 6, 7, 8, 9, 10])


a1 = np.in1d(a, 6)
print(a1)

# [False False False False False  (True) False]