# acutally in this lec we are  trying to comapre a python list and numpy arry and this file we are just coampring speed
                            # PYTHON LIST VS NUMPY ARRAY
# PYTHON LIST 
import time

# Create the lists
issa = [i for i in range(100000000)]           # Correct syntax
b = [i for i in range(100000000, 200000000)]

c = []

start = time.time()  # Start timer before the loop

for i in range(len(issa)):
    c.append(issa[i] + b[i])

end = time.time()    # End timer after loop

print("Total Time Taken:", end - start)


# output Total Time Taken: 12.844872951507568

#======================================================================================

# NUMPY 


import numpy as np
a = np.arange(100000000)
b = np.arange(100000000,200000000)

print(a,b)

start = time.time()
c = a + b
print(time.time()-start)

# time taken = 0.10043096542358398 (OUTPUT)


# we can see that the huge differce  the time taken by simple python was about 15 sec and the time taken by numpy was 3,4 sec which was very fast then the nrmal numpy