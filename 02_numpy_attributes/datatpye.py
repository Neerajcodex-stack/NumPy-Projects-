import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10 , )  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D



print(a1.dtype)      # output      # int64 telling that a1 is integer and 64 is    default byte
                                   # float64
                                    # int64
print(a2.dtype)
print(a3.dtype)