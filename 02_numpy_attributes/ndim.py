
# array attributes

import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10)  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D


print(a1)
print(a2)
print(a3)

# attributes no 1 : ndim = number of dimension we can identityfy by this command
    # lets here we can see the magical result of command ndim actually it tell the dimension either 1D 2D or 3D

a = a1.ndim 
print(a)

b = a2.ndim
print(b)

c = a3.ndim
print(c)



# OUTPUT RESULT OF COMAMND NDIM TELLING THE DIMENSION OF EXAMPLE
# 1 means 1D
# 2 means 2D
# 3 means 3D