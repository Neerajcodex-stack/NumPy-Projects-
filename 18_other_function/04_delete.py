import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)

a1 = np.delete(a,0) # a is the loction and the 0 is index location

print(a1)

# before = [ 1  3 40 52 36 50 76 21 72  4 18 77  4 49 74]

# after  = [ 3 40 52 36 50 76 21 72  4 18 77  4 49 74] 1 deleted 

# we can also do for multiple like (a,1,2,3) it delete 1 2 and 3 loction number