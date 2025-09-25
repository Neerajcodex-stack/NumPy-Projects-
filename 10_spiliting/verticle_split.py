import numpy as np


a5 = np.arange(12,24).reshape(3,4)
print(a5)

a = np.vsplit(a5,3)  #here a5 give location and 3 give in how many parts i have to cut it can be according to we want
print(a)

# output
'''before                             after verticle split
[[12 13 14 15]
 [16 17 18 19]   = = = = = = [array([[12, 13, 14, 15]]), array([[16, 17, 18, 19]]), 
                              array([[20, 21, 22, 23]])]
 [20 21 22 23]] '''