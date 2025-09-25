
# by using thsi command np.unique give the result of unique words items and selected out


import numpy as np
e = np.array([1,1,2,2,3,3,4,4,5,5,6,6])

a = np.unique(e)
print(a)

# [1 2 3 4 5 6] output because it was repeting (unique one)