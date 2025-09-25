# actualyy we already studied in matrix class 11 that it convert row into column and column into row   there are command knowna as np.transpose and shortcut was (ax.T)

import numpy as np

a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a2)
# before output
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

# after transpose
a = np.transpose(a2)
print(a)
# [[ 0  4  8]  row change into column and column cahnges into row
#  [ 1  5  9]
#  [ 2  6 10]
#  [ 3  7 11]]



'''a = ax.T    shortcut of np.transpose '''
