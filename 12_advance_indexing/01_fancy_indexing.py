import numpy as np 
# by an example

a = np.arange(24).reshape(6,4)
print(a)

'''[[ 0  1  2] output
 [ 3  4  5]
 [ 6  7  8]
 [ 9 10 11]]'''

'''hence if someone ask me to give result like [[ 0  1  2]  and [ 6  7  8] I    Can give by just coding  (::2)  but what we can do if someone ask me to find [[ 0  1  2] ,  [ 3  4  5] ,  [ 6  7  8] it was not possible with normal  indexing in this time we can use  FANCY INDESING '''


# fancy indexing 
# a = a[[0,2,3]]   # this comammnd we can use since i just have to type row number and it can give me result
# print(a)    

'''[[ 0  1  2]  output
 [ 6  7  8]
 [ 9 10 11]]'''

# # [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]
#  [12 13 14 15]
#  [16 17 18 19]
#  [20 21 22 23]]

# now if someone ask me to take out 1 row 3 row 4 row and last row of the upper given chart it can be easy with fancy indexing

b = a[[0,2,3,5]]
print(b)


'''output [[ 0  1  2  3]
 [ 8  9 10 11]
 [12 13 14 15]
 [20 21 22 23]]'''