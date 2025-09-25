# the numpy append () appends values along the mentioned axis at the end of the array

# kisi array ke last mai aur kuch add krna hai toh ahum append command ko use krte hai..............
import numpy as np
a = np.random.randint(1,100,15)   # 1d

print(a)


a1 = np.append(a,200)
print(a1)

# output  [ 51  37  58  81  73  82  35  45  17   7  35  82  59  18  99 (200) ] added 200


# we can also able to add number in last means in 2d we can also able to use append()

b = np.random.randint(1,100,24).reshape(6,4)    # 2d 
print(b)

# i want to add one more column in which all digit are ones of shape [0,1]

a2 = np.append(b,np.ones((b.shape[0],1)),axis = 1)
print(a2)

# we can also use np.random.random in place of ones and the output was ::::::::::
                # 1]
                # 1]
                # 1]  new column added
                # 1]
                # 1]
                # 1]