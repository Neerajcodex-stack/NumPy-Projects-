# is a fuction which can help in shorting directly
'''hy Sorting is Useful:
	1.	Find smallest/largest elements easily.
	2.	Useful in data analysis (like ranking).
	3.	Helps in searching (binary search works on sorted data).'''



import numpy as np

# taking an example for better understanding

a = np.random.randint(1,100,15)   # 1d

print(a)


b = np.random.randint(1,100,24).reshape(6,4)    # 2d 
print(b)



# shorting 

a1 = np.sort(a)  # row wise order
print(a1)

# for 2d 

a2 = np.sort(b)  # row wise order
print(a2)



# If i want column wise shorting(order) then use axis = 0

a1 = np.sort(a,axis = 0)
# print(a1)                        					#[14| 33|19  2]
#                                    			     [30|66 |40 19]
#                                    		     	 [33|76 |52 38]    this type of order we get 
#                                    		 		 [33|82 |55 71]
#  													 [61|90 |70 93]
#  	`									             [86|97 | 86 98]]

a2 = np.sort(b , axis = 0)
print(a2)

# if i wnat shorting order in descending order i have to do by using [::-1]


a1 = np.short(a)[::-1]    # descending order
print(a1)