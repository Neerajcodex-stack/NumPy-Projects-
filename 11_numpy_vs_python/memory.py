# in this folder we will compare that how much memory does numpy array and python array can take


# python list

a = [i for i in range(10000000)]
import sys

B = sys.getsizeof(a)
print(B)

# OUTPUT = 89095160 Bytes memory they take in python list 

#======================================================================================

# now i am taking  my another comaprision task which was numpy array

import numpy as np 
a = np.arange(10000000, dtype = np.int32)
b = sys.getsizeof(a)

print(b)

# here was unbleavile thing happen that data memory of both python and numpy was almost same 80000112 😮

# but but but we can decrease the memory of numpy array because we know the defaut value of collab made of integer64 and int64 was compulsroy we can use short like int32 int16 int8 etc.... we can decrease the memory with it 

# after using   dtype = np.int32) in my command i got output memory =  40000112
# which was almost half and i can also able to choose int16 int8


'''AT THE LAST CONCLUSION WE CAN SAY THAT NUMPY WAS VERY FAST AND ADVANCED FROM PYTHON'''