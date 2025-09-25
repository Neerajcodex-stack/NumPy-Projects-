# ravel convert any dimension array into 1d kitne bhi dimension arry ko 1d mai convert kr deta hia ravel

import numpy as np

a1 = np.arange(12).reshape(3,4)
print(a1)

''' [[ 0  1  2  3]
    [ 4  5  6  7]
    [  8  9 10 11]] we can see that it was 2d array '''  

# if i use command np.array it change it into 1d

a = a1.ravel()      # [ 0  1  2  3  4  5  6  7  8  9 10 11] changed into 1d
print(a)