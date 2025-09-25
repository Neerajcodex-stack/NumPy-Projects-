# we can see that one array having values are checked in differnt elemnt with differnt size

# actually age mai kisi number koh chat hu ki ye number yha array mai present hai ya nhi toh mai iss coammnd ko use krta hu ye bta deta hai ki ye yha present hai ya nhi is array mai....


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a) # [83 87 97 90  2  2 41 93 27 89 17 73 98 44 96]

items = [10,20,30,40,50,60,70,80,90,100]

# let check 

a = np.isin(a ,items)
print(a)   #[False False False (True)False False False False False False False False False False False]


# actually a ko run kiya toh mila result maan lo [83 87 97 90  2  2 41 93 27 89 17 73 98 44 96 aur fir maine isin comamnd diya jsiki table mai maine condition di thi ki [10,20,30,40,50,60,70,80,90,100] ye number agr a mai present ahi ko type true toh result mai ek hi true aaya hum dhek skte hai kyuki wo hai 90 jo ki condition table mai aata hai....