'''✅ What is Histogram in Simple Words?

👉 Histogram ek tarah ka bar graph hota hai jo batata hai ki data values ka distribution kaisa hai.

📊 Example Analogy:
👉 Imagine you have marks of 10 students in a class:
marks = [55, 60, 65, 70, 75, 80, 85, 90, 95, 100]

👉 Histogram batayega ki marks kaise group huye hain — jaise kitne students 50-60 marks ke beech hai, 60-70 marks ke beech hai, waise.'''


import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)


a1 = np.histogram(a,bins = [0,10,20,30,40,50,60])   # means that 0 se 10 eke beech mai kitne number hai output mai saame 10 se 20 ke bich mai kitne number hai same 30 40 ke bicha mai kitne number hai output mai ye pta chlta hai hsitogram se. hme bins apne hissab se denehote hai ....
print(a1)

#output [58 82 87 98  1 24 21 93 21  5  1 48 86 18 48]

 # array([3, 1, 3, 0, 2, 1]),,,,,,,, array([ 0, 10, 20, 30, 40, 50, 60]))

#  means of output 0 se 10 ke bicha mai 3 number hau 10 se 20 ke bich mai 1 number hai same aise hi c0nyinue....

 
