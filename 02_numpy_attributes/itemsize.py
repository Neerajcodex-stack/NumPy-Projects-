

# this command tell the every item how much size occupying in memory


import numpy as np

# lets take an exaxmple of arrays 
a1 = np.arange(10 , )  # vector 1D
a2 = np.arange(12, dtype = float).reshape(3,4) # matrix 2D
a3 = np.arange(8).reshape(2,2,2)  # tensor 3D



# let we know in a1 all item are integer and in a2 all item are float and ijn a3 all items are integer we can check by running print(a1,a2,a3)


a = a1.itemsize
print (a)

b = a2.itemsize
print(b)

c = a3.itemsize
print(c)


# if 64        if 32 taken 
# output       output
#8 bytes       4 bytes 
# 8 bytes      8 bytes 
# 8 bytes      8 bytes


# point to be remeber  =  integer 32 take 4 bytes and integr 62 take 8 bytes default 