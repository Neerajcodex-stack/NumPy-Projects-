# it absolutly work like range in python 

# like i have to make an numpy array which was made from number 1 to 10
import numpy as np
a = np.arange(1,11,2)   # if i use 2 at the last we can see all the number nuber in gap of 2
print(a)




# this can convert given numpy array into anthor shape 



b = np.arange(1,13).reshape(4,3)
print(b)

# possible when the product of both number should be equal to the total number present in table chart( 4x3 = 12 digit)
# by usnig this command i can made my own row column in arrays by its own 

# example
# #[[ 1  2  3  4]
#  [ 5  6  7  8]      3 rows 4 column
#  [ 9 10 11 12]]



# [1 3 5 7 9]      
# [[ 1  2  3]
#  [ 4  5  6]      4 rows 3 column
#  [ 7  8  9]     
#  [10 11 12]]