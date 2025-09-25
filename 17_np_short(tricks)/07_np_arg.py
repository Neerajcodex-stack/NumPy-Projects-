# arg = argument 
# the numpy.argmax()function returs the indices of the max elemnt of the array in particualr axis....


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)

# output = [10 35 54 37 58 20 77 82 44 32 23  6 77 72  2]



a1 = np.argmax(a)
print(a1)

# output = 7 means 7th number in series means 77


# now same for the 2d in whicbh i have to gave axis location due to column and row







b = np.random.randint(1,100,24).reshape(6,4)    # 2d 
print(b)

# [[66 55  9 49] = output 
#  [59  3 62 99]
#  [53 96 63 95]
#  [52  2 47 68]
#  [89  1 56  7]
#  [60 67 35 71]]


# now i have to find maximum:

a2 = np.argmax(b, axis = 0)
print(a2)
# output = [0 4 5 2]

# rowwise

a2 = np.argmax(b, axis = 1)
print(a2)


# output = [0 3 3 1 1 2] location given 


#=============================================================================================================


# same function like argmin which give minimum number series number


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)


a = np.argmin(a)
print(a)   #gives the minimun series number