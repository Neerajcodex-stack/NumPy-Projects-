# this function concatunate (mixing) a sequance of array alomng existing axis

import numpy as np

a1 = np.arange(6).reshape(2,3)
a2 = np.arange(6,12).reshape(2,3)

print(a1,a2)



# now i want to mix conactinate it these all

a3 = np.concatenate((a1,a2),axis = 0)   # axis  = 0  is for row wise concatinate and axis = 1 is for row
print(a3)


# [[0 1 2]                    concantented                    [[ 0  1  2]
#  [3 4 5]] [[ 6  7  8]  =============================>>>>>   [ 3  4  5]
#  [ 9 10 11]]                                                 [ 6  7  8]
#                                                             [ 9 10 11]]