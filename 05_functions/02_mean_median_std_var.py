import numpy as np
# lets take an exsmaple
a1  = np.arange(12).reshape(3,4)
a2  = np.arange(12,24).reshape(3,4)



a = np.mean(a1)   # output = 5.5  actually it can give the mean of whole matrix
print(a)

# similary median 

a = np.median(a1)    #output = 5.5
print(a)

 # std = standard deviation
a = np.std(a1)        #output = 3.452052529534663
print(a)
 
 # var = varience
a  = np.var(a1)   
print(a)             #output = 11.916666666666666
   

# here we can same also do it column wise and row wise

a = np.mean(a1 , axis = 1)   # output = [1.5 5.5 9.5]  actually it can give the mean of whole row
print(a)

a = np.median(a1 , axis = 0)  # output =[4. 5. 6. 7.]  actually it can give the median of whole column
print(a)

# we can continue as it var str etc.... for same 