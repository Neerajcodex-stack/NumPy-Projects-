# very important in the job of data anylist we have to check many data and we found that some data was missing and we have to deal with it ...





# but in this lec we study that if i found any missing value in numpy then how can a deal with it........



# firstly make an missing value error in numpy 

import numpy as np 

a = np.array([1,2,3,4,np.nan,6])   # nan as none which mean this number is missing but nan and none both are different 

#  when we do job of data anylatics we saw that there was many missing data in  actual data at  this time this was as a headeche for us.....at this time we do step that we remove all the (np.nan = missing value) from the data 
# 
# and in this lec we study that how can i make remove (nan = missing)  ???

# we make a bollean indedxing :



a1 = np.isnan(a)
print(a1)

# output
# False False False False  True False]

# now i can reverse it array by putting it in a 

a2 = a[~np.isnan(a)]  # here was easy we are putting bollean in a and then i use not operator which reverse the ans and then we got only number and nan is removed
print(a2)

# output
# [1. 2. 3. 4. 6.]