'''✅ Super Simple Analogy:

👉 Imagine you are in a race with 100 students.
	•	If you are at the 90th percentile, it means you ran faster than 90 students and only 10 are faster than you.
	•	If you are at the 50th percentile, you are exactly in the middle.'''







import numpy as np

a = np.random.randint(1,100,15)   # 1d

print(a)



a1 = np.percentile(a,100)    #here a give location and 100 means 100 percentile its acc to our demand
print(a1)     # output = 86.0 means maximum 



a2 = np.percentile(a , 0)
print(a2)          #  output = 13.0 minimum