# put fuction replace the specific number in aaray do editing in my array

import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a) #[] 95  98  11  41  36  72  49  30  84  34   7  17  47]


a1 = np.put(a,[0,1],[110,530])   # sbse phle loction a diya fir jake hum batyenge konse index position mai krni hain 0 n 1 aur fir kyab krna hai 
print(a1)
print(a) # [110 530  95  98  11  41  36  72  49  30  84  34   7  17  47] added 2 numbeer in first