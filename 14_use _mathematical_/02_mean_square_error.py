''' going forward in machine learning we study a concept called loss function which tells that by how which we can decrease errors it was like torch which see the path to ml 

# Mean Squared Error (MSE) is a way to measure how far predicted values are from actual values in a dataset.


# {MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_{\text{true},i} - y_{\text{pred},i})^2

# Where:
# 	•	y_{\text{true},i} → Actual value
# 	•	y_{\text{pred},i} → Predicted value
# 	•	n → Number of data points


# lets take an example we  are predict students marks on the basis of their IQ level i which we know some data 
#  let fake data be :::::

#      if IQ  == 50 then marks  ==== 50
#      if IQ  == 70 then marks  ==== 70
# but if i wright IQ == 75 then the system predict 75 as marks this prediction of marks 
# 
# 
# lets now if i run my system and saw that input i gave was IQ = 90 and marks they result was 80 this was making an error and this error making is known as MSE mean square error 

how i calculate:

marks original  = 50
predicted marks = 60          (mse calcualtion = marks original - predicted marks)^2

sqaure both  = (50-60)^2


lets take 2 errors :

1 -   (mse calcualtion = marks original - predicted marks)^2 use this formula for 1 error 

2 -   (mse calcualtion = marks original - predicted marks)^2 same use this formula for 2 error 

step 2 :

      add the both resultan error :::::::

step 3: 
      and now make the average of the resultant error ::::::

# this is actually how the formula of MSE works 
# 

# lets numerically :
# lets 3 numbers as an error in data was 60, 85 , 50 :
# 
# first number = (60 - 85)^2 = 12 # assumed
# second number = (50 - 60)^2 =   14 # assumed

# 
# now  adding both resultant 

    add = 12 + 13 = 25

# and now fianlly making the average of the resultant 
#    average  = 25/2  = = = = = ans (MSE) 😮😮  😮 😮😮😮
# '''



# this whole step we can do in sec by coding on numpy 

# creating 2 arrays 
import numpy as np
actual = np.random.randint(1,50,25)
predicted = np.random.randint(1,50,25)


print(actual)    # output [29 48 18 29 30  4 39 38 30  1 40 16 19 10 48 31 34 31 14 12 31 35 48 42 44 ]
print(predicted) # output [11 25 33 43  3 17  9 36 49 48 40 17 15 49 44 15 14  8  6 30 39 13 35 11 7]

# now we have data we can easily calculate it by doing - like (11-29)^2, (25 -48)^2 and we got and after the ans we can make average and get mse 

# but if i want it totally computarized sultion to find MSE we can make a function on numpy

def mse(actual,predicted):
   return np.mean (actual - predicted)**2 #this was easy commad we are make use the formula and here **2 is used for squre and np.mean is used to make average by dividing it by 2 easy::
a = mse(actual,predicted)
print(a)  # output 22.6576

# hurray ! we made a function by own whuch was actually made by own and it gave right result 