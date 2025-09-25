# this function reverse the order of array elements along the specific axis


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a) #[91 59 25 10 72 81 88  5 11 59 19 58 20 90 24]


a1 = np.flip(a)
print(a1)  # [24 90 20 58 19 59 11  5 88 81 72 10 25 59 91] last ka number phla aur phla last mai gya 

#==============================================================================================================


# for 2d  same axis case if i not do any axis command it can firstly do column and then do rowwise flip 

b = np.random.randint(1,100,24).reshape(6,4)    # 2d 
print(b)


a2 = np.flip(b)
print(a2) # bina axis diye ye 2 output dega jisme ek isne column mai flip aur fir row mai flip krega 



a2 = np.flip(b , axis = 0 ) # ab bs column wise hoga bs
print(a2)


a2 = np.flip(b, axis = 1) # row wise hoga flip
print(a2)