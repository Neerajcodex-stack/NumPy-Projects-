# in indexing we can always able to find a single result but in slicing i can fetch multiple results............\


# 🎯 This is how slicing works in NumPy:
# 	•	First index → rows
# 	•	Second index → columns
# 	•	: → Everything from start to end
# 	•	start:stop:step → Like normal Python slicing

import numpy as np

a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a1)

# [0 1 2 3 4 55 6 7 8 9] = a1

# let if i havre to find 2 , 3, and 4 toh mai krunga agr muje 3 digit nikalni hia toh.....

a = a1[2:5]    # Single column
a2[0, :]

print(a) 
# [2 3 4] output they all concepts are we already studied in python journey 

#======================================================================================
print(a2)     # output   [[ 0  1  2  3]
                    #    [ 4  5  6  7]
                    #    [ 8  9 10 11]]

# so if i work in 2d then and i have to result out 1 row

a = a2[0,:]   # meaning of this code here 0 is showing the 0th row and then : shows that i want all number in 0th row if i type something after : then the code is changed ..........Single row
a2[0, :]

print(a)   # output [0 1 2 3]

a = a2[:,2]  
print(a)     # [ 2  6 10] output here : means all the numbers in rows 

# if i want 5 and 6, 9 and 10 

a = a2[1:,1:3]    # Submatrix

print(a)         # output [[ 5  6]
#                          [ 9 10]]

# let if i want 0,3,8,11
a = a2[::2,::3]     #Step slicing
                             #[[ 0  3]
#                             [ 8 11]]
print(a) 

	# •	start: Kahaan se start karna hai (inclusive)
	# •	stop: Kahaan tak (exclusive)
	# •	step: Kitne steps karke next element lena hai
    #array[start : stop : step]

# lets we have to find 1,3,9,11    
a = a2[::2 , 1::2]
print(a)   #[[ 1  3]
#            [ 9 11]]

# let we have to find 4 and 7
a = a2[1,::3]    #output [4 7]
print(a)

# let we have to find 123,567
a = a2[0:2,1:]  #here decode was 0 se leke 2 tak chiye (0:2) aur uske baad muje 1 nhi chiye uske aage sab chiye
print(a) 

#🔥 Simple conclusion:
# 👉 a2[0:2, 1:] → Selects first 2 rows, and from each row, columns starting from index 1 till end.

#======================================================================================

# now we are seeing 3d which was advanced form of 2d 

a3 = np.arange(27).reshape(3,3,3)
print(a3)

#   [[ 9 10 11]
#   [12 13 14]
#   [15 16 17]]

#   [[18 19 20]
#   [21 22 23]
#   [24 25 26]]]

# now practice 3d 
# if someone said that muje phla wala chiye aur last wala chiye bich wala nhi chiye 

a =a3[::2]
print(a)      #[[ 9 10 11]   output
#                 [12 13 14]
#                 [15 16 17]]

#                 [[18 19 20]
#                 [21 22 23]
#                 [24 25 26]]]


# 2 : now if want to print 1 array ka 2 row print krna hai tabbbb??? [ 3  4  5]

a = a3[0,1]
print(a)    # output [3 4 5]


# if i want to print the 2 wala array ka bich wala column which was 10,13and 16

a = a3[1,:,1]
print(a)       #[10 13 16] output

# now if i have to find 22 23,25 and 26
a = a3[2,1:,1:]     #[[22 23]
#                    [25 26]]
print(a)


# now if i have to know about 0,2,18,20
a = a3[::2,0,::2]
print(a)            #    [[ 0  2]
#                        [18 20]] 


'''[[[ 0  1  2]
  [ 3  4  5]
  [ 6  7  8]]

 [[ 9 10 11]
  [12 13 14]    let mean i have to find 13 14 16 17
  [15 16 17]]

 [[18 19 20]  let i have also find 10,13,16
  [21 22 23]
  [24 25 26]]]'''    

# a = a3[1:2,1:,1:]  #13 14 16 17
# print(a)

# a = a3[1:2,:,1]    # [[10 13 16]] output
# print(a)

# now i have to find 21 22 24 25
a = a3[2:,1:,:2]
print(a)