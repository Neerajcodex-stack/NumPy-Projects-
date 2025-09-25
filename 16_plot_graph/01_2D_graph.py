# WE  ARE PLOTTING GRAPH USING NUMPY AND FIRST I HAVE TO MAKE ARRY :

import numpy as  np
# let example graph of straight line x = y
# let we take a as array and we gave range (-10 se leke 10 tak ke bich mai 100 numbers)


x =  np.linspace(-10,10,100)
y = x   # y formed 

print(y)


import matplotlib.pyplot as plt  # imported to saw graph


plt.plot(x,y)

plt.show()



#=============================================================================================================

# now making a graph of y = x^2 parabola 

x = np.linspace(-10,10,100) #we can add data to our according need 50 20 10 
y = x**2  #by saqaure array we can command for parabola

plt.plot(x,y)
plt.show()

#=============================================================================================================

# sin x garph 

x = np.linspace(-10,10,100)
y = np.sin(x)   # same we can do cos ten cot or any complex easily

plt.plot(x,y)
plt.show()  

#==============================================================================================================

x = np.linspace(-50,50,100)
y = x * np.log(x)

plt.plot(x,y)
plt.show()  

#=============================================================================================================

# sigmoid graph 
x = np.linspace(-40,40,100)

y = 1/(1+np.exp(-x))  # by using formula

plt.plot(x,y)
plt.show()  

#==============================================================================================================




