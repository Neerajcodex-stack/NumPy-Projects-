import numpy as np

a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a1)



# same like i9n python we can run loop in numpy

for i in a1:            # 0 1 2 3 4 5 6 7 8 9 in 1d it print all 

    print(i)

                        
for i in a2:            # [0 1 2 3]
                        # [4 5 6 7]        # in 2d it print only first 1 row only
                       #[ 8  9 10 11]
    print(i)    



for i in a3:               #[[0 1]
#                             [2 3]]
#                             [[4 5]   # in 3d it only print first 2 row only
#                             [6 7]]
    print(i)   



# no if i want to print all the data the i use and then result i will use command (nditer)

for i in np.nditer(a3):
    print(i)         # 0 1 2 3 4 5 6 7 8 9 actualy it firstly open the 3d then 2d and then give out in form of 1d