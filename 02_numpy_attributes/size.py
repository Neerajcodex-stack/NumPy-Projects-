# size tells the number of items existing here in data 



import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10)  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D

print(a2)


a = a1.size
print(a)

b = a2.size                  # example which we know
print(b)                     #[[ 0.  1.  2.  3.]            # output = 12
                             # [ 4.  5.  6.  7.]
                             # [ 8.  9. 10. 11.]]

c  = a3.size
print(c)

# output:
# 10
# 12
# 8