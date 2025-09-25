

import numpy as np
# lets take an exsmaple
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(4,3)


# actually round comand round off the value in closest integer
# A 2×3 matrix of random integers between 0 and 100 (since random numbers were [0.0, 1.0), multiplied by 100).


a = np.round(np.random.random((2,3)) * 100)
print(a)

# floor piche wale integer pr le jata hai like mano agr 6.9 hai toh roundoff dega 6 result
a = np.floor(np.random.random((2,3)) * 100)
print(a)

# ceil aage wale integer pe le jata hai maan lo 6.1 hai toh usse 7 output dega 
a = np.ceil(np.random.random((2,3)) * 100)
print(a)
