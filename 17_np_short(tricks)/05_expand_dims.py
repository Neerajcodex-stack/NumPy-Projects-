# which the help of numpy we can able to expand the n umbers that means if some digit was in 1d we can covert ointo 2d and 2d can covert into 3d...rarely used


import numpy as np
a = np.random.randint(1,100,15).shape  # 1d       output = (15) means 1d 


print(a)


a = np.expand_dims(a,axis = 0).shape  # we have to tell them axis and and location and all.....
print(a)   
                        # output = (1, 1)  here 15 changed into (1,1) means changed into 2d