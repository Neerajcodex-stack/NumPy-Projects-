# shape == command tells about the shape how many rows and column in matrix , ,, ,  ,har dimension mai kitne items hai.. . . . . . . . . . . . .. . . 


import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10)  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D



a = a1.shape
print(a)

b = a2.shape
print(b)

c = a3.shape
print(c)


# output respectively
# (10,)
# (3, 4)  # 3 rows 4 column
# (2, 2, 2)  # the first number (here 2) tells the number of 2d arrays and the another last 2 remaing number (2,2) tells the rows and number of column