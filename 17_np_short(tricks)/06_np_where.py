# the np.where returns the indices the indeces of element in an input array where the given condition is satisfied......



# simply us type ka comamnd hai jisme hum ek serires of number is konsa greater hai < konsa less hai > kosna = hai aur puri series ko ek number se replace krna ho toh hum use krnge (np.where(< >+etc)



import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)


# using comamnd 

a1 = np.where(a > 50)
print(a1)


# [71 72 70 92 35  6 81 54 65 80 93 52 26 14 32]
# (array([ 0,  1,  2,  3,  6,  7,  8,  9, 10, 11]),) position dega na ki value ex 6 ka mtlb hai series mai count krnge 6 number pe hai 35 toh wo ans hoga


# now if someone told me that number greater tahn 50 should be replace with 0 then i have to use ::::

a2 = np.where(a>50,0,a)   
''' actually coammnd was maded like this np.where(condition,true,false)means of code first i have to give condition either < > then i have to gve them what to replaced like here 0 and then if i dont want to replace false then it should be blank as a output =  [42  0  0  0  0 11 20 49  0 35 16 44 48  0 37]'''
print(a2)


# like even numbers 

a3 = np.where(a%2 == 0, 0,a)
print(a3)   # output [11  0  0 49 35  0  0 71  0 75 51  0 57  0  0]