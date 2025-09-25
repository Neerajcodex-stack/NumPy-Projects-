# wo digit jo a mai hai b mai nhi ahi9 wo isse pta chal jayengi

import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7])
b = np.array([5, 6, 7, 8, 9, 10])


a1 = np.setdiff1d(a,b)
print(a1)  # output = [1 2 3 4]