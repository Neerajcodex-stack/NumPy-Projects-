import numpy as np

a4 = np.arange(12).reshape(3,4)
a5 = np.arange(12,24).reshape(3,4)

print(a4,a5)

a = np.hstack((a4,a5))
print(a)


'''
A4             +        A5                           these are horizonally added       
[[ 0  1  2  3]         [[12 13 14 15]                 [[ 0  1  2  3 12 13 14 15]
[ 4  5  6  7]      +   [16 17 18 19]    ======>>      [ 4  5  6  7 16 17 18 19]
[ 8  9 10 11]          [20 21 22 23]]                 [ 8  9 10 11 20 21 22 23]]'


WE CAN JOIN MORE MORE MORE....(A4,A5,A4,A5,A5....)                   
 '''

